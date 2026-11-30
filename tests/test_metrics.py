from src.observability.metrics import MetricsCounter

def test_metrics_counter():
    m = MetricsCounter()
    m.inc("requests")
    m.inc("requests", 4)
    assert m.get("requests") == 5
    assert m.get("missing") == 0
