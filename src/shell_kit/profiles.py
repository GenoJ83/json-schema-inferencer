from typing import Any, Dict, Optional, Set


class ProfileManager:
    """Manages named CLI workspace profiles with recursive `extends` inheritance."""

    def __init__(self) -> None:
        self._profiles: Dict[str, Dict[str, Any]] = {}
        self.active_profile: Optional[str] = None

    def define(self, name: str, settings: Dict[str, Any], extends: Optional[str] = None) -> None:
        entry = dict(settings)
        if extends is not None:
            entry["extends"] = extends
        self._profiles[name] = entry

    def activate(self, name: str) -> None:
        if name not in self._profiles:
            raise KeyError(f"Unknown profile: {name}")
        self.active_profile = name

    def resolve(self, name: Optional[str] = None) -> Dict[str, Any]:
        target = name or self.active_profile
        if not target or target not in self._profiles:
            raise KeyError(f"Unknown profile: {target}")
        return self._resolve_recursive(target, visited=set())

    def _resolve_recursive(self, name: str, visited: Set[str]) -> Dict[str, Any]:
        if name in visited:
            raise ValueError(f"Circular profile inheritance detected at '{name}'")
        visited.add(name)
        raw = dict(self._profiles[name])
        parent = raw.pop("extends", None)
        if parent is None:
            return raw
        if parent not in self._profiles:
            raise KeyError(f"Profile '{name}' extends unknown parent '{parent}'")
        merged = self._resolve_recursive(parent, visited)
        merged.update(raw)
        return merged
