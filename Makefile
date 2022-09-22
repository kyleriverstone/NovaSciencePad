help:
	@echo "prompt        - show the latest prompt"
	@echo "test          - run pytest"

prompt:
	python scripts/notebook_cli.py

test:
	pytest
