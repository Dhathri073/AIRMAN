import pytest
from sqlmodel import Session
from app.db.database import engine
from app.db.models import Sortie, User, Aircraft, SortieStatus
from app.services.sortie_service import release_sortie


def setup_module(module):
    # ensure DB
    from app.db.database import init_db
    init_db()


def test_dispatcher_can_release_sortie():
    with Session(engine) as session:
        # create dispatcher and resources
        user = User(full_name="Dispatch", email="d@example.com", role="DISPATCHER")
        session.add(user)
        session.commit()
        session.refresh(user)
        ac = Aircraft(registration="VT-TST", aircraft_type="Cessna", status="READY")
        session.add(ac)
        session.commit()
        session.refresh(ac)
        s = Sortie(sortie_number="T100", cadet_id=1, instructor_id=2, aircraft_id=ac.id, base_id=1, lesson_type="Test", status="SCHEDULED")
        session.add(s)
        session.commit()
        session.refresh(s)
        out = release_sortie(session, s.id, user)
        assert out.status == SortieStatus.RELEASED
