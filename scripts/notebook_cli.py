"""Simple CLI to get the next research spark."""
import argparse
import json
import random
from pathlib import Path
from typing import List

from src.notebook import IdeaEngine, ResearchNote


def load_prompts(path: Path) -> List[str]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as handle:
        payload = json.load(handle)
    return payload.get("prompts", [])


def build_note(title: str, body: str) -> ResearchNote:
    return ResearchNote(title=title, body=body, tags=["prompt", "generated"])


def main() -> None:
    parser = argparse.ArgumentParser(description="Spin up a notebook idea.")
    parser.add_argument("--prompts", type=Path, default=Path("data/prompts.json"))
    parser.add_argument("--count", type=int, default=1)
    args = parser.parse_args()
    prompts = load_prompts(args.prompts)
    engine = IdeaEngine(prompts)
    for _ in range(args.count):
        prompt = engine.next_idea() or "Tweak a previous experiment"
        note = build_note("Prompt", prompt)
        print(note.summary())


if __name__ == "__main__":
    main()
