import pytest
from sqlmodel import Session, select
from app.db.database import engine
from app.db.models import Sortie, Aircraft, User, Defect, SortieStatus
from app.services.sortie_service import mark_airborne
from app.services.defect_service import create_defect
from app.services.audit_service import log_audit


def test_cannot_mark_scheduled_airborne():
    from app.db.database import init_db
    init_db()
    with Session(engine) as session:
        ac = Aircraft(registration="VT-ZZ", aircraft_type="Cessna", status="READY")
        session.add(ac)
        session.commit()
        session.refresh(ac)
        s = Sortie(sortie_number="T300", cadet_id=1, instructor_id=2, aircraft_id=ac.id, base_id=1, lesson_type="Test", status="SCHEDULED")
        session.add(s)
        session.commit()
        session.refresh(s)
        user = User(full_name="Inst", email="i@example.com", role="INSTRUCTOR")
        session.add(user)
        session.commit()
        session.refresh(user)
        with pytest.raises(Exception):
            mark_airborne(session, s.id, user)


def test_grounded_aircraft_cannot_be_released():
    from app.db.database import init_db
    init_db()
    with Session(engine) as session:
        ac = Aircraft(registration="VT-GR", aircraft_type="Cessna", status="GROUNDED")
        session.add(ac)
        session.commit()
        session.refresh(ac)
        s = Sortie(sortie_number="T400", cadet_id=1, instructor_id=2, aircraft_id=ac.id, base_id=1, lesson_type="Test", status="SCHEDULED")
        session.add(s)
        session.commit()
        session.refresh(s)
        user = User(full_name="Dispatch", email="d2@example.com", role="DISPATCHER")
        session.add(user)
        session.commit()
        session.refresh(user)
        from app.services.sortie_service import release_sortie
        with pytest.raises(Exception):
            release_sortie(session, s.id, user)


def test_sortie_cannot_close_before_approval():
    from app.db.database import init_db
    init_db()
    with Session(engine) as session:
        ac = Aircraft(registration="VT-CL", aircraft_type="Cessna", status="LANDED")
        session.add(ac)
        session.commit()
        session.refresh(ac)
        s = Sortie(sortie_number="T500", cadet_id=1, instructor_id=2, aircraft_id=ac.id, base_id=1, lesson_type="Test", status="LANDED")
        session.add(s)
        session.commit()
        session.refresh(s)
        user = User(full_name="Dispatch", email="d3@example.com", role="DISPATCHER")
        session.add(user)
        session.commit()
        session.refresh(user)
        from app.services.sortie_service import close_sortie
        with pytest.raises(Exception):
            close_sortie(session, s.id, user)


def test_aircraft_grounded_on_defect():
    from app.db.database import init_db
    init_db()
    with Session(engine) as session:
        ac = Aircraft(registration="VT-D1", aircraft_type="Cessna", status="READY")
        session.add(ac)
        session.commit()
        session.refresh(ac)
        user = User(full_name="Maint", email="m@example.com", role="MAINTENANCE_OFFICER")
        session.add(user)
        session.commit()
        session.refresh(user)
        payload = {"aircraft_id": ac.id, "sortie_id": None, "reported_by": user.id, "severity": "HIGH", "description": "Engine issue"}
        d = create_defect(session, payload, user.id)
        session.refresh(ac)
        assert ac.status == 'GROUNDED' or ac.status.name == 'GROUNDED'


def test_audit_log_created_on_release():
    from app.db.database import init_db
    init_db()
    with Session(engine) as session:
        user = User(full_name="Dispatch", email="d5@example.com", role="DISPATCHER")
        session.add(user)
        session.commit()
        session.refresh(user)
        ac = Aircraft(registration="VT-AUD", aircraft_type="Cessna", status="READY")
        session.add(ac)
        session.commit()
        session.refresh(ac)
        s = Sortie(sortie_number="T600", cadet_id=1, instructor_id=2, aircraft_id=ac.id, base_id=1, lesson_type="Test", status="SCHEDULED")
        session.add(s)
        session.commit()
        session.refresh(s)
        from app.services.sortie_service import release_sortie
        out = release_sortie(session, s.id, user)
        from sqlmodel import select
        from app.db.models import AuditLog
        stmt = select(AuditLog).where(AuditLog.action == 'release_sortie')
        rows = session.exec(stmt).all()
        assert rows and len(rows) >= 1