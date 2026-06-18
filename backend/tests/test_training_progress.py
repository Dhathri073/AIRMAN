import pytest
from sqlmodel import Session
from app.db.database import engine
from app.db.models import TrainingProgress, User
from app.services.training_service import submit_training, approve_training


def test_instructor_can_submit_and_cadet_cannot():
    from app.db.database import init_db
    init_db()
    with Session(engine) as session:
        instr = User(full_name="Inst", email="i@example.com", role="INSTRUCTOR")
        cadet = User(full_name="Cadet", email="c@example.com", role="CADET")
        session.add(instr)
        session.add(cadet)
        session.commit()
        session.refresh(instr)
        session.refresh(cadet)
        tp = TrainingProgress(sortie_id=1, cadet_id=2, instructor_id=instr.id, lesson_type="Test", maneuver_score=4, communication_score=4, situational_awareness_score=4, remarks="ok")
        session.add(tp)
        session.commit()
        session.refresh(tp)
        out = submit_training(session, tp.id, instr)
        assert str(out.status) == 'SUBMITTED' or getattr(out.status, 'name', None) == 'SUBMITTED'
        with pytest.raises(Exception):
            submit_training(session, tp.id, cadet)

def test_cfi_can_approve():
    from app.db.database import init_db
    init_db()
    with Session(engine) as session:
        cfi = User(full_name="CFI", email="cfi@example.com", role="CFI")
        instr = User(full_name="Inst", email="i2@example.com", role="INSTRUCTOR")
        session.add(cfi)
        session.add(instr)
        session.commit()
        session.refresh(cfi)
        session.refresh(instr)
        tp = TrainingProgress(sortie_id=1, cadet_id=2, instructor_id=instr.id, lesson_type="Test2", maneuver_score=4, communication_score=4, situational_awareness_score=4, remarks="ok", status="SUBMITTED")
        session.add(tp)
        session.commit()
        session.refresh(tp)
        out = approve_training(session, tp.id, cfi)
        assert str(out.status) == 'APPROVED' or getattr(out.status, 'name', None) == 'APPROVED'
