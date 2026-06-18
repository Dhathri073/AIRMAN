# Architecture Overview

Backend: FastAPI + SQLModel + Alembic, services for business logic and RBAC enforced server-side.

Frontend: React + TypeScript + TanStack Query + Vite; Tailwind placeholder styles. Mock header-based auth for demo (`X-User-Email`, `X-User-Role`).

Data is normalized across models (users, bases, aircraft, sorties, training_progress, defects, audit_logs). Business rules implemented in services to ensure correctness.
