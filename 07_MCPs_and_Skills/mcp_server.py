"""
MWFG Engagement MCP Server

A simple MCP server that exposes MWFG engagement data as tools.
Run with:  uv run python mcp_server.py
Or:        uvx mcp run mcp_server.py

The server exposes two tools:
  - get_workstream_status(name) — returns status for a named workstream
  - get_risks(severity)         — returns risks at a given severity level
"""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("MWFG Engagement Server")

# Engagement data (in production this would come from a real data source)
WORKSTREAMS = {
    "ws1": {
        "name": "AI-Assisted Loan Underwriting",
        "status": "Pilot live (Q3 2025)",
        "completion": "62% of pilot applications completing in <48 hours",
        "target": "<2 days for 80% of applications by full launch (Q1 2026)",
        "model_accuracy": "0.84 AUC-ROC (target: >0.85)",
        "override_rate": "18% (target: <25%)",
    },
    "ws2": {
        "name": "Intelligent Call Center Agent",
        "status": "In development — blocked",
        "blocker": "PII handling approval pending from MWFG legal",
        "go_nogo_date": "2025-10-15",
        "target": "30% deflection rate by Q1 2026",
        "tech_stack": "GPT-4o-mini, ChromaDB, custom Python harness",
    },
    "ws3": {
        "name": "Compliance Reporting Automation",
        "status": "Complete (Q2 2025)",
        "outcome": "94% reduction in analyst time (20 days → 1.2 days per quarter)",
        "audit": "100% of reports passed external audit review",
    },
}

RISKS = {
    "High": [
        {"id": "R1", "risk": "PII handling approval delays WS2 launch", "owner": "MWFG Legal + Accenture PMO", "status": "Active"},
        {"id": "R2", "risk": "Model accuracy falls below 0.85 AUC in production", "owner": "Accenture Data & AI", "status": "Monitoring"},
    ],
    "Medium": [
        {"id": "R3", "risk": "Genesys integration complexity underestimated", "owner": "Accenture Technology", "status": "Active"},
        {"id": "R4", "risk": "Underwriter adoption slower than planned", "owner": "MWFG Change Management", "status": "Mitigated"},
    ],
    "Low": [
        {"id": "R5", "risk": "LLM provider pricing changes affect budget", "owner": "Accenture Finance", "status": "Monitoring"},
    ],
}


@mcp.tool()
def get_workstream_status(name: str) -> str:
    """
    Get the current status of an MWFG engagement workstream.
    Use 'ws1', 'ws2', or 'ws3' as the name.
    """
    key = name.lower().replace(" ", "")
    ws = WORKSTREAMS.get(key)
    if not ws:
        return f"Unknown workstream: {name}. Valid options: ws1, ws2, ws3"
    lines = [f"**{ws['name']}**"]
    lines += [f"- {k.replace('_', ' ').title()}: {v}" for k, v in ws.items() if k != "name"]
    return "\n".join(lines)


@mcp.tool()
def get_risks(severity: str = "High") -> str:
    """
    Get all risks at a given severity level.
    Severity options: High, Medium, Low
    """
    risks = RISKS.get(severity.capitalize(), [])
    if not risks:
        return f"No risks found at severity: {severity}"
    lines = [f"**{severity} severity risks:**"]
    for r in risks:
        lines.append(f"- [{r['id']}] {r['risk']} (Owner: {r['owner']}, Status: {r['status']})")
    return "\n".join(lines)


if __name__ == "__main__":
    mcp.run()
