PYTHON   = python3
PIP      = pip
MAIN_SRC = src/main.py
LIB_DIR  = mazegen
PROJECT_DIR = .

install:
	$(pip) install -e .
run:
	$(PYTHON) $(MAIN_SRC)