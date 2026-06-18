"""
mock_data.py
------------
Simulated, fragmented supply-chain data for Titan Manufacturing Corporation (TMC).

In the real case study the data is scattered across EDI feeds, supplier emails,
and spreadsheets, with no visibility beyond Tier-1 suppliers. Here we fake those
three sources so the agents have something concrete (and deliberately messy) to
reason over. The "hidden" insight baked into the data is a Tier-2 concentration
risk: two different Tier-1 suppliers depend on the SAME Tier-2 alloy mill.
"""

# --- Source 1: EDI feed (structured shipment/ETA records) ----------------------
EDI_SHIPMENTS = [
    {
        "shipment_id": "SHP-1001",
        "tier1_supplier": "ACME Bearings",
        "part": "CNC spindle bearings",
        "part_id": "BRG-220",
        "qty": 500,
        "promised_eta_days": 3,
        "status_signal": "port_congestion",  # ETA at risk
        "carrier": "OceanLink",
    },
    {
        "shipment_id": "SHP-1002",
        "tier1_supplier": "Pacific Hydraulics",
        "part": "Hydraulic actuators",
        "part_id": "ACT-540",
        "qty": 120,
        "promised_eta_days": 6,
        "status_signal": "on_track",
        "carrier": "RoadFreight",
    },
    {
        "shipment_id": "SHP-1003",
        "tier1_supplier": "Delta Electronics",
        "part": "PLC control modules",
        "part_id": "PLC-77",
        "qty": 60,
        "promised_eta_days": 4,
        "status_signal": "supplier_reported_delay",
        "carrier": "AirCargo",
    },
]

# --- Source 2: Supplier emails (unstructured free text) ------------------------
SUPPLIER_EMAILS = [
    {
        "from": "logistics@delta-electronics.com",
        "subject": "Re: PO-88421 PLC modules",
        "body": (
            "Heads up - we are seeing a ~5 day slip on PLC-77 modules. Our chip "
            "supplier (Shenzhen MicroChips) had a line outage. We will confirm a "
            "firm date Friday."
        ),
    },
    {
        "from": "ops@acme-bearings.com",
        "subject": "Alloy supply note",
        "body": (
            "FYI our raw alloy comes from Nippon Steel Alloys. They flagged "
            "reduced output this month due to an energy curtailment."
        ),
    },
]

# --- Source 3: Spreadsheet export (Tier-1 -> Tier-2 mapping + plant buffers) ----
SUPPLIER_SPREADSHEET = [
    # tier1, the tier2 it secretly depends on, and what raw input it supplies
    {"tier1_supplier": "ACME Bearings", "tier2_supplier": "Nippon Steel Alloys", "raw_input": "bearing-grade steel alloy"},
    {"tier1_supplier": "Pacific Hydraulics", "tier2_supplier": "Nippon Steel Alloys", "raw_input": "high-pressure steel alloy"},
    {"tier1_supplier": "Delta Electronics", "tier2_supplier": "Shenzhen MicroChips", "raw_input": "microcontroller chips"},
]

# Plant inventory buffers (days of stock on hand before a line stops)
PLANT_BUFFERS = [
    {"part_id": "BRG-220", "days_of_buffer": 2, "line": "CNC machining line", "downtime_cost_per_day_usd": 180000},
    {"part_id": "ACT-540", "days_of_buffer": 9, "line": "Assembly line B", "downtime_cost_per_day_usd": 45000},
    {"part_id": "PLC-77", "days_of_buffer": 3, "line": "Robotics cell 4", "downtime_cost_per_day_usd": 90000},
]

# Pre-qualified alternate suppliers (for the mitigation agent to consider)
ALTERNATE_SUPPLIERS = [
    {"part_id": "BRG-220", "alt_supplier": "EuroBear GmbH", "lead_time_days": 5, "price_premium_pct": 12, "qualified": True},
    {"part_id": "PLC-77", "alt_supplier": "NorthBridge Controls", "lead_time_days": 7, "price_premium_pct": 20, "qualified": True},
]
