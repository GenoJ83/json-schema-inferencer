from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass
class DiffEntry:
    path: str
    change_type: str  # ADDED, REMOVED, MODIFIED
    before: Any = None
    after: Any = None


class StructuredDiffRenderer:
    """Computes deep dot-path diffs between nested mappings and formats terminal output."""

    @classmethod
    def diff(cls, left: Dict[str, Any], right: Dict[str, Any], prefix: str = "") -> List[DiffEntry]:
        entries: List[DiffEntry] = []
        keys = sorted(set(left.keys()) | set(right.keys()))
        for key in keys:
            path = f"{prefix}.{key}" if prefix else key
            if key not in left:
                entries.append(DiffEntry(path, "ADDED", None, right[key]))
            elif key not in right:
                entries.append(DiffEntry(path, "REMOVED", left[key], None))
            elif isinstance(left[key], dict) and isinstance(right[key], dict):
                entries.extend(cls.diff(left[key], right[key], prefix=path))
            elif left[key] != right[key]:
                entries.append(DiffEntry(path, "MODIFIED", left[key], right[key]))
        return entries

    @classmethod
    def render_text(cls, entries: List[DiffEntry]) -> str:
        if not entries:
            return "No differences detected."
        lines = []
        for e in entries:
            if e.change_type == "ADDED":
                lines.append(f"+ {e.path}: {e.after!r}")
            elif e.change_type == "REMOVED":
                lines.append(f"- {e.path}: {e.before!r}")
            else:
                lines.append(f"~ {e.path}: {e.before!r} -> {e.after!r}")
        return "\n".join(lines)
