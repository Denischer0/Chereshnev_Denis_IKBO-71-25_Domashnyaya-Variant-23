PY ?= python3
IN ?= examples/network.conf
OUT ?= out.xml

.PHONY: run test

run:
	PYTHONPATH=src $(PY) -m confxml --input $(IN) --output $(OUT)

test:
	PYTHONPATH=src $(PY) -m pytest tests
