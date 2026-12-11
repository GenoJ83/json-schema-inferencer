from src.workflows.checkpoint import CheckpointStore


def test_checkpoint_store_roundtrip_and_invalidation():
    store = CheckpointStore()
    store.save("parse", {"file": "a.yml", "strict": True}, {"ok": True})
    assert store.get_if_fresh("parse", {"strict": True, "file": "a.yml"}) == {"ok": True}
    assert store.get_if_fresh("parse", {"file": "b.yml", "strict": True}) is None

    restored = CheckpointStore.from_json(store.export_json())
    assert restored.get_if_fresh("parse", {"file": "a.yml", "strict": True}) == {"ok": True}
