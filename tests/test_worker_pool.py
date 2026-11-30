from src.concurrency.worker_pool import BatchWorkerPool

def test_worker_pool():
    pool = BatchWorkerPool(concurrency=2)
    res = pool.run_all(lambda x: x * 2, [1, 2, 3])
    assert len(res) == 3
    assert res[0]["data"] == 2
