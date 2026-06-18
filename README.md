# AIRMAN Skynet - Flight Ops Module

This repository contains a mini fullstack module for flight dispatch and training progress tracking.

Backend: FastAPI + SQLModel
Frontend: React + TypeScript + TanStack Query (scaffold)

See `/docs` for architecture and API contract.

Quickstart (backend):

```powershell
make backend-install
make backend-test
make backend-seed
make backend-run
```

Frontend quickstart:

```bash
make frontend-install
make frontend-dev
```

Production frontend build:

```bash
make frontend-build
```

Docker quickstart:

```bash
make docker-up
```

Contributions: follow the business rules in the project brief; enforce RBAC server-side.
