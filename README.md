# TMC Supply Chain — Agentic AI Demo (CrewAI × Gemini)

A working multi-agent demo for **Section 2 (Supply Chain Volatility & Risk)** of the
Titan Manufacturing Corporation case study. Built with **CrewAI** and the **Google
Gemini free tier**.

---

## The supply chain problem (from the case)

| Symptom | Root cause |
|---|---|
| Supplier delays +28%, $14M/qtr in line stoppages | No real-time ETA prediction |
| Tier-2 issues found only *after* production stalls | No visibility beyond Tier-1 |
| Expedited logistics spend +52% | Reactive, not predictive, decisions |
| Data in email, EDI, spreadsheets | Fragmented, siloed operational data |

---

## Agentic AI solution options

Four distinct agentic patterns can address this. They can be deployed standalone or
combined — **this demo combines all four into one "Control Tower" crew.**

**Option A — Supply Chain Control Tower (multi-agent monitoring + response).**
A standing crew that continuously ingests fragmented data, predicts disruptions, and
recommends actions. Highest value, broadest scope. *(This is what the demo builds.)*

**Option B — N-Tier Visibility Agent.**
Specialises in mapping Tier-1 → Tier-2 → Tier-3 dependencies and surfacing
*concentration risk* (multiple Tier-1 suppliers depending on one upstream source).
Directly targets the "found only after production stalls" gap.

**Option C — Predictive ETA & Expedite-Optimiser Agent.**
Turns weak signals (port congestion, weather, supplier notes) into ETA forecasts and
decides *expedite vs. wait* on a pure cost basis — attacks the +52% freight spend.

**Option D — Autonomous Alternate-Sourcing Agent.**
On a detected disruption, finds and qualifies backup suppliers and drafts the
procurement action, weighing price premium against avoided downtime cost.

| Option | Targets | Autonomy level |
|---|---|---|
| A. Control Tower | All four symptoms | Recommend (human-in-the-loop) |
| B. N-Tier Visibility | Hidden Tier-2 risk | Detect & alert |
| C. ETA / Expedite | Freight spend + stoppages | Recommend / auto-decide |
| D. Alternate Sourcing | Stoppages | Recommend & draft PO |

---

## What the demo does

The crew runs four agents in sequence over deliberately *fragmented, messy* mock data
(EDI feed + supplier emails + a spreadsheet), with one insight hidden in the data: two
Tier-1 suppliers secretly depend on the **same Tier-2 alloy mill**.

```
Data Aggregator  ->  Tier-2 Risk Analyst  ->  Disruption Forecaster  ->  Mitigation Planner
   (unify data)        (find hidden risk)        (predict stoppages)        (recommend action + $ rationale)
```

Output is an executive brief: the top risks, a recommended action per part with a
dollar justification, and one structural fix for the root cause.

---

## Setup & run

1. **Get a free Gemini API key** at https://aistudio.google.com/apikey (no credit card).

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set your key and run:**
   ```bash
   export GEMINI_API_KEY="your_key_here"
   python supply_chain_crew.py
   ```

   Optional — use the higher-rate-limit lite model:
   ```bash
   export GEMINI_MODEL="gemini/gemini-2.5-flash-lite"
   ```

### Free-tier notes
- Free tier covers **Flash / Flash-Lite** models (Pro is paid-only as of 2026).
- Typical limits: ~10–30 requests/min, ~250–1,500 requests/day depending on model.
- This crew makes a small number of calls per run, well within free limits. If you hit
  an HTTP 429, wait ~30s (rate limit) or switch to `flash-lite` for more headroom.

---

## Files
- `supply_chain_crew.py` — the 4-agent crew, tools, and tasks
- `mock_data.py` — fragmented mock data (EDI, emails, spreadsheet, buffers)
- `requirements.txt` — dependencies

## Extending it
- Swap a mock tool for a real one (e.g. point `read_edi_feed` at a real EDI/API).
- Add a **Robotics Coordination** or **Predictive Maintenance** crew for the other
  case-study sections and orchestrate them together.
- Move from *recommend* to *act* by giving the Mitigation agent a tool that drafts a
  real purchase order (keep a human approval step).
