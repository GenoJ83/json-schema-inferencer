from src.concurrency.queue import PriorityTaskQueue

def test_task_queue():
    q = PriorityTaskQueue(maxsize=2)
    assert q.enqueue("job1") is True
    assert q.enqueue("job2") is True
    assert q.enqueue("job3") is False
    assert q.dequeue() == "job1"
