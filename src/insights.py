from collections import Counter
from typing import Iterable, List

from src.notebook import ResearchNote


def tally_tags(notes: Iterable[ResearchNote]) -> List[str]:
    counts = Counter(tag for note in notes for tag in note.tags)
    return [tag for tag, _ in counts.most_common(5)]


def focus_indicator(note: ResearchNote) -> str:
    important = {"prompt", "prototype", "review"}
    return "focused" if important.intersection(note.tags) else "drifting"


def best_note(notes: Iterable[ResearchNote]) -> ResearchNote:
    sorted_notes = sorted(notes, key=lambda n: n.created, reverse=True)
    return sorted_notes[0]
