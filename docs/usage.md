# Usage Notes for Nova Science Pad

This personal toolkit is intentionally simple: a CLI that can score and list prompts, plus a tiny notebook structure that keeps a record of notes. The idea is to show that a real solo project can ship small, steady features.

## Typical workflow
1. Update `data/prompts.json` with new sparks from recent articles.
2. Run `python scripts/notebook_cli.py` to see a prompt and jot down a note in the `Notebook` object.
3. Save drafts in `examples` or `changelog` for later review, as if you are saving a lab notebook.

## Why it feels real
- The CLI assumes a developer afternoon: no fancy UI, just a script that prints note summaries.
- By keeping prompts and notes separated, the project can later adopt a web interface or integrate into a deferred web3 ledger.
- The documentation is intentionally short so it matches a manageable, solitary pace.
