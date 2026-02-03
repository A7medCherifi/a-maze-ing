PYTHON   = python3
PIP      = pip
MAIN_SRC = a_maze_ing.py
LIB_DIR  = mazegen
CONFIG   = config.txt
DEBUG = pdb

install:
	$(PIP) install -e .

run:
	$(PYTHON) $(MAIN_SRC) $(CONFIG)

debug:
	$(PYTHON) -m $(DEBUG) $(MAIN_SRC) $(CONFIG)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf *.egg-info

lint:
	flake8 .
	mypy . \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

.PHONY: install run debug clean lint
