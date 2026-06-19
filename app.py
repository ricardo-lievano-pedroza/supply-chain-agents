"""
app.py
------
Streamlit front-end for the TMC Supply Chain Control Tower demo.

Tab 1 tells the story of the problem this agent crew solves and how the
agentic system is built (architecture, tools, LLM, memory).
Tab 2 lets you actually run the 4-agent CrewAI crew on demand against the
mock fragmented data and watch each agent's output stream in.
"""

import contextlib
import io
import os

import streamlit as st

import mock_data as data
import supply_chain_crew as sc
from glossary import GLOSSARY

st.set_page_config(
    page_title="TMC Supply Chain Control Tower",
    page_icon="🚚",
    layout="wide",
)

STAGES = [
    ("Data Aggregator", "🗂️", "Unifies the EDI feed, supplier emails, and spreadsheet into one view."),
    ("Tier-2 Risk Analyst", "🔗", "Maps Tier-1 → Tier-2 dependencies and flags concentration risk."),
    ("Disruption Forecaster", "📉", "Checks ETA risk against plant buffers and quantifies $ exposure."),
    ("Mitigation Planner", "🛠️", "Recommends reroute / alternate-source / expedite, with $ rationale."),
]

# ---------------------------------------------------------------------------
# Sidebar — shared configuration
# ---------------------------------------------------------------------------
st.sidebar.header("⚙️ Configuration")
api_key = st.sidebar.text_input(
    "Gemini API key",
    type="password",
    value=os.environ.get("GEMINI_API_KEY", ""),
    help="Free key, no credit card: https://aistudio.google.com/apikey",
)
model = st.sidebar.selectbox(
    "Model",
    ["gemini/gemini-2.5-flash", "gemini/gemini-2.5-flash-lite"],
    help="Switch to flash-lite if you hit an HTTP 429 free-tier rate limit.",
)
st.sidebar.caption("The key is used only for this session's API calls and is never stored.")

tab_story, tab_demo = st.tabs(["📖 Project Overview", "🚦 Live Demo"])

# ---------------------------------------------------------------------------
# TAB 1 — Storytelling: problem, architecture, LLM, memory, impact
# ---------------------------------------------------------------------------
with tab_story:
    st.title("🚚 TMC Supply Chain Control Tower")
    st.caption("An agentic AI demo for Titan Manufacturing Corporation — built with CrewAI × Google Gemini")

    st.header("1. The problem")
    st.markdown(
        "Titan Manufacturing Corporation (TMC) runs its supply chain reactively. "
        "Visibility stops at Tier-1 suppliers, and the data needed to see trouble "
        "coming is scattered across systems nobody reads together."
    )
    st.table(
        {
            "Symptom": [
                "Supplier delays +28%, $14M/quarter in line stoppages",
                "Tier-2 issues found only after production stalls",
                "Expedited logistics spend +52%",
                "Data lives in email, EDI, and spreadsheets",
            ],
            "Root cause": [
                "No real-time ETA prediction",
                "No visibility beyond Tier-1",
                "Reactive, not predictive, decisions",
                "Fragmented, siloed operational data",
            ],
        }
    )

    st.header("2. The impact")
    c1, c2, c3 = st.columns(3)
    c1.metric("Line stoppage cost", "$14M / quarter")
    c2.metric("Supplier delay increase", "+28%")
    c3.metric("Expedited freight spend increase", "+52%")
    st.markdown(
        "Every quarter, TMC pays twice: once in **stoppages** it didn't see coming, "
        "and again in **panic-priced freight** to unwind the damage. Both costs trace "
        "back to the same root cause — nobody connects the dots across data sources "
        "fast enough to act before the line stops."
    )

    st.header("3. The opportunity")
    st.markdown(
        "None of TMC's raw data is actually missing — it already exists in the EDI "
        "feed, in supplier emails, in a spreadsheet someone maintains by hand. What's "
        "missing is a system that reads **all of it, continuously, and reasons across "
        "it** the way a tireless senior analyst would. That's a natural fit for an "
        "agentic LLM system: each data source becomes a tool, each reasoning step "
        "becomes a specialised agent, and the chain of agents turns fragmented facts "
        "into a ranked, dollar-quantified action plan."
    )

    st.header("4. What the agents solve")
    st.markdown("Four agentic patterns can address the case; this demo combines all four into one crew.")
    opt_cols = st.columns(4)
    options = [
        ("A. Control Tower", "All four symptoms", "Recommend (human-in-the-loop)", "This demo."),
        ("B. N-Tier Visibility", "Hidden Tier-2 risk", "Detect & alert", "Built into Agent 2 below."),
        ("C. ETA / Expedite", "Freight spend + stoppages", "Recommend / auto-decide", "Built into Agents 3–4 below."),
        ("D. Alternate Sourcing", "Stoppages", "Recommend & draft PO", "Built into Agent 4 below."),
    ]
    for col, (name, targets, autonomy, note) in zip(opt_cols, options):
        with col:
            st.markdown(f"**{name}**")
            st.caption(f"Targets: {targets}")
            st.caption(f"Autonomy: {autonomy}")
            st.caption(note)

    st.header("5. Agentic system architecture")
    st.markdown(
        "Built with **CrewAI**, running a `Process.sequential` crew of four agents. "
        "Each agent has its own role/goal/backstory, its own subset of tools, and "
        "shares one Gemini LLM client. Tasks run in order and each task's output is "
        "passed as `context` into the next task, so the chain reasons over an "
        "increasingly refined picture rather than re-reading raw data from scratch."
    )

    arch_cols = st.columns(4)
    for col, (name, icon, desc) in zip(arch_cols, STAGES):
        with col:
            st.markdown(f"### {icon}\n**{name}**")
            st.caption(desc)
    st.markdown(
        "<div style='text-align:center; color:gray;'>"
        "&rarr; each agent's output flows into the next as context &rarr;"
        "</div>",
        unsafe_allow_html=True,
    )

    st.subheader("Tools (today: mock data — in production: live systems)")
    st.markdown(
        """
| Tool | Used by | Mock source today | Real source at deployment |
|---|---|---|---|
| `read_edi_feed` | Data Aggregator, Disruption Forecaster | `mock_data.EDI_SHIPMENTS` | EDI/X12 feed or TMS API |
| `read_supplier_emails` | Data Aggregator, Tier-2 Risk Analyst | `mock_data.SUPPLIER_EMAILS` | Mailbox ingestion + NLP extraction |
| `read_supplier_spreadsheet` | Data Aggregator, Tier-2 Risk Analyst | `mock_data.SUPPLIER_SPREADSHEET` | ERP/SRM Tier-1→Tier-2 dependency export |
| `read_plant_buffers` | Disruption Forecaster, Mitigation Planner | `mock_data.PLANT_BUFFERS` | MES/ERP inventory & downtime-cost tables |
| `read_alternate_suppliers` | Mitigation Planner | `mock_data.ALTERNATE_SUPPLIERS` | Supplier qualification / SRM database |
"""
    )
    st.caption(
        "Each tool is a plain Python function decorated with `@tool(...)`. CrewAI exposes its "
        "docstring to the LLM as a function-calling schema, so the agent decides *when* "
        "to call it; today it returns mock JSON, but swapping in a real API/database call "
        "requires no change to the agents or tasks."
    )

    st.header("6. The LLM — what it is and how it's used")
    st.markdown(
        """
- **Model:** Google **Gemini** via CrewAI's `LLM` wrapper (LiteLLM under the hood) —
  `gemini/gemini-2.5-flash` by default, or `gemini/gemini-2.5-flash-lite` for higher
  free-tier rate limits. Gemini **Pro** is paid-only, so the demo deliberately targets
  the **free tier** (no credit card).
- **Temperature 0.3** — kept low because this is operational reasoning (cost math,
  risk ranking), not creative writing; consistency across runs matters more than variety.
- **One shared LLM client, four agent "personas"** — all four agents call the *same*
  Gemini model and client; what differentiates them is their role/goal/backstory and
  which tools they're allowed to call, not the underlying model.
- **How each call is made:** CrewAI runs a ReAct-style loop per task. The agent is
  given its role/goal/backstory, the task description and expected output, the
  outputs of upstream tasks (`context=[...]`), and the JSON-schema "function
  signatures" of its tools. The LLM decides, turn by turn, whether to call a tool
  (the tool result is fed back in) or to produce the final answer that satisfies
  `expected_output`. `Process.sequential` guarantees the four tasks run in the fixed
  order Aggregate → Tier-2 → Forecast → Mitigate.
"""
    )

    st.header("7. Memory — today vs. at deployment")
    mem_col1, mem_col2 = st.columns(2)
    with mem_col1:
        st.subheader("Today (this demo)")
        st.markdown(
            """
- **No persistent memory.** Each run is stateless — re-running the script re-reads
  the mock data from a blank slate.
- The only "memory" in play is CrewAI's **task `context`**: each task's textual
  output is passed forward to the next task within a *single* sequential run, then
  discarded when the crew finishes.
- There is no vector store, no database, no recollection of a previous day's run.
"""
        )
    with mem_col2:
        st.subheader("At deployment, this would add:")
        st.markdown(
            """
- **Short-term memory** — a RAG-backed working memory (CrewAI's built-in
  `Memory` support, backed by e.g. Chroma) so the crew can recall earlier steps
  *within* a longer-running monitoring session, not just within one task chain.
- **Entity memory** — persistent records for recurring entities (suppliers, parts,
  plants) so e.g. "Nippon Steel Alloys" risk history accumulates across runs
  instead of being rediscovered every time.
- **Long-term memory** — a vector store of past disruptions and the mitigations
  that worked, so the Mitigation Planner's recommendations improve over time
  instead of reasoning from zero each run.
- A **live data store** (replacing the mock module) that the agents query against
  current state, since a real Control Tower runs continuously, not once.
"""
        )

    st.header("8. How these agents are meant to be used")
    st.markdown(
        """
- **Trigger:** scheduled (e.g. every few hours) or event-driven (new EDI update,
  new supplier email, inventory dip) rather than run manually — this demo's
  "click to run" button stands in for that scheduler.
- **Human-in-the-loop:** the crew's output is a *recommendation* — an executive
  brief with dollar-justified actions — not an autonomous purchase order. A human
  approves before money moves or a supplier is switched.
- **Escalation path:** the Mitigation Planner's recommendation can hand off to a
  procurement system to draft (not auto-send) a PO, keeping a human approval gate
  exactly where Option D in the case study calls for one.
- **Extending the crew:** swap any one mock tool for a real integration without
  touching the agents/tasks, or add further crews (Predictive Maintenance,
  Robotics Coordination) and orchestrate them alongside this one.
"""
    )

    st.header("9. Conclusion & expected impact")
    st.markdown(
        """
This demo shows that the four pain points in TMC's case — late visibility, hidden
Tier-2 concentration risk, reactive expediting, and fragmented data — share one fix:
a standing multi-agent system that reads every data source continuously and reasons
across them before the line stops, not after.

**Expected impact at deployment:**
- Surfacing Tier-2 concentration risk *before* a disruption (not after a stall)
  directly attacks the root cause behind the $14M/quarter stoppage cost.
- Quantified expedite-vs-wait decisions, instead of reflexive expediting, target the
  +52% freight spend increase.
- A single unified view across EDI, email, and spreadsheets removes the lag between
  "a supplier emailed a warning" and "the plant knows about it."
- Because every recommendation carries a dollar rationale, leadership can act (or
  decline to act) with the trade-off already quantified, not guessed at.
"""
    )

    st.header("📚 Glossary")
    st.caption("Every term used on this page and in the slide deck, defined in plain English — no prior context needed.")
    with st.expander("Open glossary", expanded=False):
        glossary_search = st.text_input("Filter terms", placeholder="e.g. Tier-2, memory, EDI...")
        query = glossary_search.strip().lower()
        for category, terms in GLOSSARY:
            matches = [
                (term, definition)
                for term, definition in terms
                if not query or query in term.lower() or query in definition.lower()
            ]
            if not matches:
                continue
            st.subheader(category)
            for term, definition in matches:
                st.markdown(f"**{term}** — {definition}")

# ---------------------------------------------------------------------------
# TAB 2 — Live demo
# ---------------------------------------------------------------------------
with tab_demo:
    st.title("🚦 Run the Control Tower on demand")
    st.markdown(
        "This runs the real 4-agent CrewAI crew from "
        "[`supply_chain_crew.py`](supply_chain_crew.py) against the deliberately "
        "fragmented mock data below. Each agent call goes to Gemini live, so a full "
        "run typically takes **30–90 seconds** and makes a handful of API calls."
    )

    with st.expander("📂 View the fragmented input data the agents will read"):
        d1, d2 = st.columns(2)
        with d1:
            st.markdown("**EDI shipment feed**")
            st.dataframe(data.EDI_SHIPMENTS, use_container_width=True)
            st.markdown("**Tier-1 → Tier-2 dependency spreadsheet**")
            st.dataframe(data.SUPPLIER_SPREADSHEET, use_container_width=True)
        with d2:
            st.markdown("**Plant inventory buffers**")
            st.dataframe(data.PLANT_BUFFERS, use_container_width=True)
            st.markdown("**Qualified alternate suppliers**")
            st.dataframe(data.ALTERNATE_SUPPLIERS, use_container_width=True)
        st.markdown("**Supplier emails (unstructured)**")
        for email in data.SUPPLIER_EMAILS:
            st.markdown(f"> **From:** {email['from']}  \n> **Subject:** {email['subject']}  \n> {email['body']}")

    st.divider()

    run_clicked = st.button(
        "▶️ Run Control Tower Demo",
        type="primary",
        disabled=not api_key,
        help="Enter a Gemini API key in the sidebar to enable this." if not api_key else None,
    )
    if not api_key:
        st.info("Enter a free Gemini API key in the sidebar to run the demo. Get one at https://aistudio.google.com/apikey")

    if run_clicked:
        st.markdown("#### Agent progress")
        stage_slots = [st.empty() for _ in STAGES]
        for slot, (name, icon, desc) in zip(stage_slots, STAGES):
            slot.info(f"{icon} **{name}** — queued")

        progress = {"i": 0}
        log_buffer = io.StringIO()

        def on_task_done(output):
            i = progress["i"]
            if i < len(stage_slots):
                name, icon, _ = STAGES[i]
                raw = getattr(output, "raw", None) or str(output)
                with stage_slots[i].container():
                    st.success(f"{icon} **{name}** — done")
                    with st.expander(f"View {name} output", expanded=False):
                        st.markdown(raw)
            progress["i"] += 1

        error_box = st.container()
        result = None
        try:
            with st.spinner("Calling Gemini and running the crew..."):
                with contextlib.redirect_stdout(log_buffer):
                    crew = sc.build_crew(api_key=api_key, model=model, task_callback=on_task_done)
                    result = crew.kickoff()
        except Exception as exc:
            with error_box:
                st.error(f"The crew run failed: {exc}")
                if "429" in str(exc) or "rate" in str(exc).lower():
                    st.warning(
                        "This looks like a Gemini free-tier rate limit. Wait ~30s and retry, "
                        "or switch to gemini-2.5-flash-lite in the sidebar."
                    )

        if result is not None:
            st.markdown("### 📋 Final executive brief")
            st.markdown(str(result))

            with st.expander("🪵 Full verbose agent trace (raw CrewAI log)"):
                st.code(log_buffer.getvalue() or "(no output captured)")
