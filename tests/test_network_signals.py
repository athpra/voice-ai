from app.network_signals import get_network_status


def test_known_degraded_cell_returns_summary():
    result = get_network_status("GNB1042-C1")
    assert result["status"] == "degraded"
    assert result["summary"]


def test_healthy_cell_returns_none():
    assert get_network_status("GNB1037-C1") is None


def test_unknown_cell_returns_none():
    assert get_network_status("GNB9999-C1") is None


def test_missing_cell_id_returns_none():
    assert get_network_status(None) is None
    assert get_network_status("") is None
