UV = uv
PROJECT = pac_man
F ?= .

install:
	$(UV) sync

run:
	$(UV) run python -m $(PROJECT) config.json

test:
	$(UV) run python -m test_levels config.json

lint:
	$(UV) run flake8 --exclude=.venv/ $(F)
	$(UV) run mypy $(F) --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

debug:
	$(UV) run python -m pdb $(PROJECT)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +


.PHONY: install run lint debug clean
