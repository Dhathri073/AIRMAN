PYTHON=python
PIP=$(PYTHON) -m pip
VENV=.venv
ACTIVATE=.venv\Scripts\Activate.ps1

.PHONY: help backend-install backend-test backend-seed backend-run frontend-install frontend-dev frontend-build docker-up docker-down

help:
	@echo "Available commands:"
	@echo "  make backend-install    # create venv and install backend dependencies"
	@echo "  make backend-test       # run backend pytest suite"
	@echo "  make backend-seed       # seed the backend database"
	@echo "  make backend-run        # start the backend server"
	@echo "  make frontend-install   # install frontend dependencies"
	@echo "  make frontend-dev       # run frontend dev server"
	@echo "  make frontend-build     # build frontend assets"
	@echo "  make docker-up          # bring up services with Docker Compose"
	@echo "  make docker-down        # stop Docker Compose services"

backend-install:
	$(PYTHON) -m venv $(VENV)
	$(ACTIVATE)
	$(PIP) install -r backend/requirements.txt
	$(PIP) install pytest

backend-test:
	cd backend && $(PYTHON) -m pytest -q

backend-seed:
	cd backend && $(PYTHON) -m app.seed

backend-run:
	cd backend && uvicorn app.main:app --reload --app-dir app

frontend-install:
	cd frontend && npm install

frontend-dev:
	cd frontend && npm run dev

frontend-build:
	cd frontend && npm run build

docker-up:
	docker compose up --build

docker-down:
	docker compose down
