from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, Iterable, List, Optional


@dataclass
class ResearchNote:
    title: str
    body: str
    tags: List[str]
    created: datetime = field(default_factory=datetime.utcnow)
    metadata: Dict[str, str] = field(default_factory=dict)

    def summary(self) -> str:
        tags = ", ".join(self.tags)
        return f"{self.title} ({tags})"


class Notebook:
    def __init__(self) -> None:
        self._notes: List[ResearchNote] = []

    def add_note(self, note: ResearchNote) -> None:
        self._notes.append(note)

    def find_by_tag(self, tag: str) -> List[ResearchNote]:
        return [note for note in self._notes if tag in note.tags]

    def recent(self, limit: int = 5) -> List[ResearchNote]:
        return sorted(self._notes, key=lambda note: note.created, reverse=True)[:limit]

    def tags(self) -> Iterable[str]:
        seen = {tag for note in self._notes for tag in note.tags}
        return sorted(seen)


class IdeaEngine:
    def __init__(self, prompts: Optional[Iterable[str]] = None) -> None:
        self.prompts = list(prompts or [])

    def seed(self, lines: Iterable[str]) -> None:
        self.prompts.extend(lines)

    def next_idea(self) -> Optional[str]:
        if not self.prompts:
            return None
        return self.prompts[0]
