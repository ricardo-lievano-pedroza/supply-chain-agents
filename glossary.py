"""
glossary.py
-----------
Single source of truth for every term used in app.py and build_deck.py,
defined in plain English so a reader needs no prior context.

GLOSSARY is an ordered list of (category, [(term, definition), ...]) tuples.
Both the Streamlit app and the slide-deck generator import this list so the
wording never drifts between the two.
"""

GLOSSARY = [
    (
        "Agentic AI & System Architecture",
        [
            ("Agent", "An AI \"worker\" assigned a specific role, goal, and backstory; it uses tools and an LLM to complete tasks within that narrow job."),
            ("Agentic AI", "AI systems that don't just answer a single question, but plan, choose tools, and take multi-step action toward a goal on their own."),
            ("Crew", "In CrewAI, the full team of agents plus the tasks they're assigned, run together as one coordinated unit."),
            ("CrewAI", "The open-source Python framework used to build this demo; it provides the Agent, Task, Crew, and tool building blocks."),
            ("Task", "A single unit of work given to one agent, with a description, an expected output, and optionally the outputs of earlier tasks as context."),
            ("Context (task context)", "The output of an earlier task, passed forward so a later agent can build on it instead of starting from scratch."),
            ("Sequential process", "A way of running a crew where tasks execute one after another in a fixed order, each seeing the previous task's result."),
            ("Tool", "A plain function an agent can call to fetch information (e.g. read a data feed); the agent itself decides when calling it is useful."),
            ("Function calling", "The mechanism that lets an LLM request that a specific tool/function be run and get its result back, instead of only generating text."),
            ("Human-in-the-loop", "A design choice where the AI recommends an action but a person must approve it before anything actually happens (e.g. before money is spent)."),
            ("Control Tower", "A standing system that continuously monitors a supply chain end-to-end and surfaces risks and recommended actions, instead of reacting after a problem occurs."),
            ("Executive brief", "A short, decision-ready summary written for leadership: the key risks, a recommended action, and a structural fix."),
        ],
    ),
    (
        "LLM & AI Concepts",
        [
            ("LLM (Large Language Model)", "The AI model (here, Google Gemini) that reads instructions and data and generates text or decisions; it's the \"brain\" behind every agent."),
            ("Gemini", "Google's family of LLMs. This demo uses the free-tier \"Flash\" and \"Flash-Lite\" versions; the \"Pro\" version is paid-only."),
            ("LiteLLM", "A library that lets CrewAI talk to many different LLM providers (Gemini, OpenAI, etc.) through one consistent interface."),
            ("Temperature", "A setting (0-1) that controls how random or creative an LLM's answers are; a low value (0.3 here) gives more consistent, predictable output."),
            ("ReAct loop", "Short for \"Reason + Act\": the agent alternates between thinking about what to do next and calling a tool, until it has enough information to answer."),
            ("API key", "A private, password-like code that authorizes calls to an LLM provider's service; required to run the live demo."),
            ("Rate limit / HTTP 429", "A cap on how many requests you can make to a free API in a given time window; hitting it returns an HTTP 429 error, meaning \"slow down.\""),
            ("JSON schema (tool schema)", "A structured description, written in JSON, of what a tool expects and returns; the LLM reads it to know how to call the tool correctly."),
        ],
    ),
    (
        "Memory Concepts",
        [
            ("Short-term memory", "Memory that lasts only for the current session or run, letting an agent recall what just happened a few steps ago."),
            ("Long-term memory", "Memory that persists across separate runs (e.g. stored in a database), so the system \"remembers\" lessons from weeks ago."),
            ("Entity memory", "A form of memory that tracks facts about specific recurring things (a supplier, a part, a plant) over time, rather than a whole conversation."),
            ("Vector store / vector database", "A database that stores text as numeric \"embeddings\" so similar information can be found by meaning, not just exact keyword match."),
            ("RAG (Retrieval-Augmented Generation)", "A technique where the system first retrieves relevant stored information, then feeds it to the LLM so its answer is grounded in real data instead of guesswork."),
            ("Chroma / ChromaDB", "An example of an open-source vector database that could store this system's long-term memory in a real deployment."),
        ],
    ),
    (
        "Supply Chain & Business Terms",
        [
            ("Tier-1 supplier", "A company that sells directly to the manufacturer (TMC) — the suppliers TMC has a direct relationship with."),
            ("Tier-2 supplier", "A supplier to TMC's Tier-1 suppliers — one step further upstream, and usually invisible to TMC without special effort."),
            ("N-tier visibility", "The ability to see risk not just at Tier-1, but several supplier layers upstream (Tier-2, Tier-3, etc.)."),
            ("Concentration risk", "The danger that several seemingly independent suppliers all secretly depend on the same single upstream source, so one disruption hits all of them at once."),
            ("EDI (Electronic Data Interchange)", "A standardized digital format companies use to exchange business documents, like shipment records, automatically between systems."),
            ("ETA (Estimated Time of Arrival)", "The promised or predicted delivery date for a shipment."),
            ("Days of buffer", "How many days a plant can keep running on the inventory it already has on hand before a missing part stops the line."),
            ("Downtime cost", "The dollar cost, per day, of a production line standing idle because a needed part hasn't arrived."),
            ("Line stoppage", "When a manufacturing line has to stop running, usually because a required part or material isn't available."),
            ("Expedite / expedited freight", "Paying extra to rush a shipment (e.g. switching from ocean to air freight) to make up for a delay, usually at a price premium."),
            ("Purchase order (PO)", "A formal document a buyer sends a supplier to order goods, including price and quantity — the actual trigger for procurement spend."),
            ("Alternate / backup supplier", "A pre-approved second source for a part, used to avoid relying on a single supplier that might fail to deliver."),
            ("Port congestion", "A delay caused by ships and cargo backing up at a port, slowing how fast goods can be unloaded and move onward."),
            ("SRM (Supplier Relationship Management)", "The business systems and processes a company uses to track, qualify, and manage its suppliers."),
            ("ERP (Enterprise Resource Planning)", "The core business software a company uses to manage operations like inventory, finance, and procurement in one system."),
            ("MES (Manufacturing Execution System)", "Software that tracks and controls production on the factory floor in real time."),
            ("TMS (Transportation Management System)", "Software used to plan, execute, and track the shipping and freight of goods."),
        ],
    ),
]


def iter_terms():
    """Yield (category, term, definition) for every entry, in order."""
    for category, terms in GLOSSARY:
        for term, definition in terms:
            yield category, term, definition


def to_markdown() -> str:
    lines = ["# Glossary — TMC Supply Chain Control Tower\n",
             "Every term used in the Streamlit app and the slide deck, defined in plain English.\n"]
    for category, terms in GLOSSARY:
        lines.append(f"\n## {category}\n")
        for term, definition in terms:
            lines.append(f"- **{term}** — {definition}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    with open("GLOSSARY.md", "w", encoding="utf-8") as f:
        f.write(to_markdown())
    print("Wrote GLOSSARY.md")
