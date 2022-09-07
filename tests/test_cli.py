import json
from pathlib import Path

from scripts.notebook_cli import load_prompts


def test_load_prompts_from_json(tmp_path: Path) -> None:
    payload = {"prompts": ["test one", "test two"]}
    file_path = tmp_path / "prompts.json"
    file_path.write_text(json.dumps(payload), encoding="utf-8")
    prompts = load_prompts(file_path)
    assert prompts == payload["prompts"]
