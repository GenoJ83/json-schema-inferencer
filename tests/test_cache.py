from src.cache.lru_cache import MemoryLruCache

def test_lru_cache():
    cache = MemoryLruCache(capacity=2)
    cache.set("a", 1)
    cache.set("b", 2)
    cache.set("c", 3)
    assert cache.get("a") is None
    assert cache.get("b") == 2
    assert cache.get("c") == 3
