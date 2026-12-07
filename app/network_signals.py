"""Synthetic stand-in for a live network-signals feed.

This is a static lookup table, not a connection to a real RAN/NOC system or
to the sibling mobile-noc-agent-demo prototype -- the two are separate demos
with no shared runtime. It exists so this app can show what it would do with
a live network signal (notice a caller's home cell has a known issue and
factor that into the conversation) without depending on another service
being up. Replace this with a real call into a network-intelligence agent
once that integration exists -- see docs/architecture.md#network-signal-correlation.

Cell IDs follow the naming convention mobile-noc-agent-demo uses for its
synthetic 12-gNB, 36-cell network ("<site>-C<sector>", sites GNB1037..GNB1048)
so the correlation lines up with that prototype's staged scenario: GNB1042-C1
is the cell its PCI-confusion fault is staged on.
"""

_KNOWN_ISSUES: dict[str, dict[str, str]] = {
    "GNB1042-C1": {
        "status": "degraded",
        "summary": (
            "Handover failures since this morning, traced to a small cell "
            "commissioned nearby that's reusing a neighbour's PCI -- "
            "flagged for the network team, a fix is already in progress."
        ),
    },
    "GNB1043-C1": {
        "status": "degraded",
        "summary": (
            "Elevated handover failures from a neighbouring small cell's "
            "PCI conflict -- flagged for the network team, a fix is "
            "already in progress."
        ),
    },
}


def get_network_status(cell_id: str | None) -> dict[str, str] | None:
    """Returns {"status": "degraded", "summary": ...} for a cell with a
    known issue, or None if the cell is healthy, unknown, or not given."""
    if not cell_id:
        return None
    return _KNOWN_ISSUES.get(cell_id)
