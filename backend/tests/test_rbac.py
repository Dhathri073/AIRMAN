import pytest
from sqlmodel import Session
from app.db.database import engine
from app.db.models import Sortie, User, Aircraft
from app.services.sortie_service import release_sortie


def test_cadet_cannot_release():
    from app.db.database import init_db
    init_db()
    with Session(engine) as session:
        user = User(full_name="Cadet", email="c@example.com", role="CADET")
        session.add(user)
        session.commit()
        session.refresh(user)
        ac = Aircraft(registration="VT-RBAC", aircraft_type="Cessna", status="READY")
        session.add(ac)
        session.commit()
        session.refresh(ac)
        s = Sortie(sortie_number="T200", cadet_id=1, instructor_id=2, aircraft_id=ac.id, base_id=1, lesson_type="Test", status="SCHEDULED")
        session.add(s)
        session.commit()
        session.refresh(s)
        with pytest.raises(Exception):
            release_sortie(session, s.id, user)
