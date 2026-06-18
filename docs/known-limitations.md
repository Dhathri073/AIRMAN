# Known Limitations

- Auth is mocked via headers; production should use JWT/OAuth with proper session management.
- Alembic initial schema is defined in `backend/app/db/migrations/versions/0001_initial.py`; future schema changes should use `alembic revision --autogenerate`.
- Frontend is a functional scaffold — business logic wired minimally, UI needs polish and validation.
- Concurrency and transactional edge-cases (e.g., race between defect creation and sortie close) need stronger DB-level locking in production.
- No persistent file storage for attachments; no email/notification integration.
