.PHONY: test-unit test-integration test-all lint format backend dev start stop eval run

run:
	python main.py

start:
	python main.py

stop:
	python main.py --stop

eval:
	python main.py --eval

test-unit:
	pytest tests/ -v --ignore=tests/e2e -m "not live and not integration"

test-integration:
	INTEGRATION_TESTS=1 pytest tests/ -v -s -m integration

test-all:
	pytest tests/ -v --ignore=tests/e2e -m "not live"

lint:
	ruff check backend/

format:
	ruff format backend/

backend:
	python backend/main.py

dev:
	cd frontend && npm run dev
