.PHONY: test lint security analyze

test:
	python -m unittest discover -s tests -v

lint:
	python -m compileall -q irtool tools tests
	python -m py_compile irtool/*.py tools/*.py tests/*.py

security:
	python tools/security_checks.py

analyze:
	python -m irtool.cli sample-data/events.jsonl
