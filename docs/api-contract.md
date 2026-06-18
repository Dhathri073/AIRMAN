# API Contract

Summary of the most important endpoints (JSON request/response):

- `POST /auth/login` - mock login (email, role)
- `GET /auth/me` - mock guidance
- `GET /users` - admin only
- `GET /aircraft` - list aircraft
- `PATCH /aircraft/{id}/ground` - ground aircraft (maintenance)
- `PATCH /aircraft/{id}/ready` - mark ready
- `POST /sorties` - create sortie
- `PATCH /sorties/{id}/release` - dispatcher
- `PATCH /sorties/{id}/airborne` - instructor/dispatcher
- `PATCH /sorties/{id}/landed` - instructor/dispatcher
- `PATCH /sorties/{id}/close` - closes only after training approval
- `POST /training-progress` - instructor creates
- `PATCH /training-progress/{id}/submit` - instructor submits
- `PATCH /training-progress/{id}/approve` - CFI approves
- `POST /defects` - report defect (grounds aircraft)
- `PATCH /defects/{id}/resolve` - resolve defect
- `GET /audit-logs` - audit trail

Refer to code for full request/response shapes (Pydantic schemas in `backend/app/schemas`).
