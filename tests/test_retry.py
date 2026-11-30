from src.resilience.retry import RetryExecutor
import pytest

def test_retry_executor():
    attempts = [0]
    def flaky():
        attempts[0] += 1
        if attempts[0] < 2: raise ValueError("Transient glitch")
        return "success"

    assert RetryExecutor.execute_with_retry(flaky, max_attempts=3) == "success"
    assert attempts[0] == 2
