"""
supply_chain_crew.py
--------------------
TMC "Supply Chain Control Tower" — an agentic demo for the Titan Manufacturing
case study, built with CrewAI and Google Gemini (free tier).

It tackles the four pain points from Section 2 of the case:
  - Supplier delivery delays  (+28%)
  - Line stoppages from missing parts ($14M/quarter)
  - Tier-2 issues found only AFTER production stalls
  - Expedited logistics spend  (+52%)

The crew has four specialised agents that run in sequence:
  1. Data Aggregator        -> unify EDI + email + spreadsheet into one picture
  2. Tier-2 Risk Analyst    -> expose hidden multi-tier / concentration risk
  3. Disruption Forecaster  -> predict which shipments will breach buffers
  4. Mitigation Planner     -> recommend reroute / alternate-source / expedite

Run:
    export GEMINI_API_KEY="your_free_key_from_https://aistudio.google.com/apikey"
    python supply_chain_crew.py
"""

import os
import json

from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import tool

import mock_data as data


# ---------------------------------------------------------------------------
# 1. Configure the Gemini LLM (free tier)
# ---------------------------------------------------------------------------
# Free-tier friendly models: "gemini/gemini-2.5-flash" or the lighter, higher-
# rate-limit "gemini/gemini-2.5-flash-lite". Pro models are paid-only.
DEFAULT_GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini/gemini-2.5-flash")


def get_llm(api_key: str, model: str | None = None) -> LLM:
    """Build the shared Gemini LLM client used by every agent in the crew."""
    return LLM(
        model=model or DEFAULT_GEMINI_MODEL,
        api_key=api_key,
        temperature=0.3,  # low temperature = more consistent operational reasoning
    )


# ---------------------------------------------------------------------------
# 2. Tools — these give the agents access to the (mock) fragmented data sources
# ---------------------------------------------------------------------------
@tool("Read EDI shipment feed")
def read_edi_feed() -> str:
    """Return structured in-transit shipment records with promised ETAs."""
    return json.dumps(data.EDI_SHIPMENTS, indent=2)


@tool("Read supplier emails")
def read_supplier_emails() -> str:
    """Return unstructured supplier email text that may contain delay warnings."""
    return json.dumps(data.SUPPLIER_EMAILS, indent=2)


@tool("Read supplier spreadsheet")
def read_supplier_spreadsheet() -> str:
    """Return the Tier-1 -> Tier-2 dependency map exported from a spreadsheet."""
    return json.dumps(data.SUPPLIER_SPREADSHEET, indent=2)


@tool("Read plant inventory buffers")
def read_plant_buffers() -> str:
    """Return days-of-buffer per part and the cost of a line stoppage."""
    return json.dumps(data.PLANT_BUFFERS, indent=2)


@tool("List qualified alternate suppliers")
def read_alternate_suppliers() -> str:
    """Return pre-qualified backup suppliers with lead time and price premium."""
    return json.dumps(data.ALTERNATE_SUPPLIERS, indent=2)


# ---------------------------------------------------------------------------
# 3. Agents + 4. Tasks + 5. Crew — assembled together so the Streamlit demo
#    and the CLI can both build a fresh crew with a user-supplied key/model.
# ---------------------------------------------------------------------------
def build_crew(api_key: str, model: str | None = None, task_callback=None) -> Crew:
    """Construct the four-agent Control Tower crew.

    api_key/model let callers (e.g. the Streamlit app) supply a key entered
    in the UI instead of relying on an environment variable. task_callback,
    if given, is invoked with each Task's TaskOutput as it completes — used
    by the UI to stream progress agent-by-agent.
    """
    llm = get_llm(api_key, model)

    data_aggregator = Agent(
        role="Supply Chain Data Aggregator",
        goal=(
            "Pull together TMC's fragmented logistics data (EDI feed, supplier "
            "emails, spreadsheet) into one clean, unified view of every in-transit "
            "shipment and its supplier."
        ),
        backstory=(
            "You are a meticulous data-integration specialist. TMC's data lives in "
            "silos and you are the only one who reads all of it. You never invent "
            "data; you only consolidate what the tools return."
        ),
        tools=[read_edi_feed, read_supplier_emails, read_supplier_spreadsheet],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    tier2_analyst = Agent(
        role="Multi-Tier Risk Analyst",
        goal=(
            "Expose risk hiding below Tier-1: identify Tier-2 dependencies and any "
            "concentration risk where multiple Tier-1 suppliers rely on the same "
            "Tier-2 source."
        ),
        backstory=(
            "You specialise in n-tier supply network mapping. You know that the most "
            "expensive surprises come from a shared upstream supplier nobody was "
            "watching. You connect email mentions of raw materials to the dependency map."
        ),
        tools=[read_supplier_spreadsheet, read_supplier_emails],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    disruption_forecaster = Agent(
        role="Disruption Forecaster",
        goal=(
            "Predict which shipments will actually cause a line stoppage by comparing "
            "ETA risk signals against the days-of-buffer at the plant, and quantify "
            "the financial exposure."
        ),
        backstory=(
            "You are a predictive-operations analyst. You turn weak signals (port "
            "congestion, a supplier email, reduced upstream output) into a ranked, "
            "quantified list of what will break first and how much it costs per day."
        ),
        tools=[read_edi_feed, read_plant_buffers],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    mitigation_planner = Agent(
        role="Mitigation & Procurement Planner",
        goal=(
            "For each high-risk shipment, recommend the best action — reroute, "
            "switch to a qualified alternate supplier, or expedite — and justify the "
            "expedite-vs-wait trade-off in dollar terms."
        ),
        backstory=(
            "You are a pragmatic procurement strategist. You hate paying for expedited "
            "freight unless the math demands it, and you always weigh premium cost "
            "against the downtime cost it avoids."
        ),
        tools=[read_alternate_suppliers, read_plant_buffers],
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    aggregate_task = Task(
        description=(
            "Use your tools to read the EDI feed, supplier emails, and the supplier "
            "spreadsheet. Produce a single consolidated table of every in-transit "
            "shipment: shipment_id, Tier-1 supplier, part, quantity, promised ETA, "
            "and any risk signal you find (including signals only mentioned in emails)."
        ),
        expected_output=(
            "A clean consolidated list of all shipments with their ETA and any "
            "risk signal, plus a 2-line note on which data source each signal came from."
        ),
        agent=data_aggregator,
        callback=task_callback,
    )

    tier2_task = Task(
        description=(
            "Using the dependency map and supplier emails, map each Tier-1 supplier to "
            "its Tier-2 source. Flag any Tier-2 supplier that more than one Tier-1 "
            "relies on (concentration risk), and call out any Tier-2 supplier that an "
            "email says has reduced output or an outage."
        ),
        expected_output=(
            "A short Tier-2 risk briefing: the dependency map, the concentration risk "
            "(named Tier-2 supplier + the Tier-1 suppliers exposed to it), and which "
            "Tier-2 suppliers currently have a warning signal."
        ),
        agent=tier2_analyst,
        context=[aggregate_task],
        callback=task_callback,
    )

    forecast_task = Task(
        description=(
            "Combine the consolidated shipment view and the Tier-2 risk briefing with "
            "the plant inventory buffers. For each at-risk shipment, decide whether the "
            "likely delay exceeds the days-of-buffer for that part. Rank the shipments "
            "by stoppage risk and compute the daily downtime cost exposure for any that "
            "would breach buffer."
        ),
        expected_output=(
            "A ranked risk list. For each shipment: part, days of buffer, estimated "
            "delay, whether it breaches buffer (YES/NO), and the $/day downtime exposure "
            "if it does. End with the single most urgent item."
        ),
        agent=disruption_forecaster,
        context=[aggregate_task, tier2_task],
        callback=task_callback,
    )

    mitigation_task = Task(
        description=(
            "For each shipment the forecaster flagged as breaching buffer, propose the "
            "best mitigation using the qualified alternate suppliers and the downtime "
            "costs. Where expediting or switching suppliers carries a premium, compare "
            "that premium against the downtime cost avoided and recommend the cheaper "
            "path. Finish with a concise executive brief for TMC leadership."
        ),
        expected_output=(
            "An executive brief: (1) top risks in one paragraph, (2) a recommended "
            "action per high-risk part with the dollar rationale, (3) one structural "
            "recommendation to fix the root cause (e.g. the Tier-2 concentration risk)."
        ),
        agent=mitigation_planner,
        context=[aggregate_task, tier2_task, forecast_task],
        callback=task_callback,
    )

    return Crew(
        agents=[data_aggregator, tier2_analyst, disruption_forecaster, mitigation_planner],
        tasks=[aggregate_task, tier2_task, forecast_task, mitigation_task],
        process=Process.sequential,
        verbose=True,
    )


def main() -> None:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit(
            "Set GEMINI_API_KEY first.\n"
        )

    print("\n" + "=" * 70)
    print("  TMC SUPPLY CHAIN CONTROL TOWER  —  running CrewAI x Gemini")
    print("=" * 70 + "\n")

    crew = build_crew(api_key)
    result = crew.kickoff()

    print("\n" + "=" * 70)
    print("  FINAL EXECUTIVE BRIEF")
    print("=" * 70 + "\n")
    print(result)


if __name__ == "__main__":
    main()
