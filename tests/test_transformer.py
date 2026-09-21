from src.transform.transformer import PipelineTransformer

def test_pipeline_transformer():
    p = PipelineTransformer()
    p.add_step(lambda s: s.strip())
    p.add_step(lambda s: s.upper())
    assert p.apply("  antigravity  ") == "ANTIGRAVITY"
