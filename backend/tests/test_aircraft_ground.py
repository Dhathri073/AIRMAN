from sqlmodel import Session, select
from app.db.database import engine, init_db
from app.db.models import Aircraft, User, AuditLog
from app.services.aircraft_service import ground_aircraft


def test_maintenance_can_ground_and_audit():
    init_db()
    with Session(engine) as session:
        ac = Aircraft(registration="VT-TST2", aircraft_type="Cessna", status="READY")
        session.add(ac)
        session.commit()
        session.refresh(ac)
        user = User(full_name="Maint", email="m2@example.com", role="MAINTENANCE_OFFICER")
        session.add(user)
        session.commit()
        session.refresh(user)
        out = ground_aircraft(session, ac.id, user.id)
        assert out.status == 'GROUNDED' or getattr(out.status, 'name', None) == 'GROUNDED'
        stmt = select(AuditLog).where(AuditLog.action == 'ground_aircraft')
        rows = session.exec(stmt).all()
        assert rows and len(rows) >= 1
