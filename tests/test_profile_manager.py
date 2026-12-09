import pytest
from src.shell_kit.profiles import ProfileManager


def test_profile_inheritance_and_overrides():
    pm = ProfileManager()
    pm.define("base", {"timeout": 30, "format": "json", "retries": 2})
    pm.define("prod", {"timeout": 10, "strict": True}, extends="base")
    pm.activate("prod")

    resolved = pm.resolve()
    assert resolved == {"timeout": 10, "format": "json", "retries": 2, "strict": True}


def test_profile_detects_circular_extends():
    pm = ProfileManager()
    pm.define("a", {"x": 1}, extends="b")
    pm.define("b", {"y": 2}, extends="a")
    with pytest.raises(ValueError, match="Circular"):
        pm.resolve("a")
