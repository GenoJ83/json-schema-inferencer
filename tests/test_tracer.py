from src.observability.tracer import ExecutionSpan

def test_execution_span():
    span = ExecutionSpan("parse_operation")
    d = span.finish()
    assert d >= 0.0
    assert len(span.span_id) == 16
