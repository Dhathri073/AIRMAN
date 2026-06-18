from sqlmodel import Session
from app.db.database import engine
from app.db.models import Base, User, Aircraft, Sortie, TrainingProgress, Defect
from datetime import datetime, timedelta

def run_seed():
    with Session(engine) as session:
        # bases
        b1 = Base(name="Mumbai", code="BOM", location="Mumbai")
        b2 = Base(name="Bangalore", code="BLR", location="Bengaluru")
        session.add(b1)
        session.add(b2)
        session.commit()
        session.refresh(b1)
        session.refresh(b2)
        # users
        users = [
            User(full_name="Admin User", email="admin@example.com", role="ADMIN"),
            User(full_name="Dispatch Officer", email="dispatch@example.com", role="DISPATCHER"),
            User(full_name="Capt. Rao", email="rao@example.com", role="INSTRUCTOR"),
            User(full_name="Chief FI", email="cfi@example.com", role="CFI"),
            User(full_name="Arjun Menon", email="arjun@example.com", role="CADET"),
            User(full_name="Maint Officer", email="maint@example.com", role="MAINTENANCE_OFFICER"),
        ]
        for u in users:
            session.add(u)
        session.commit()
        # aircraft
        ac1 = Aircraft(registration="VT-ABC", aircraft_type="Cessna 172", base_id=b1.id, status="READY", tbo_remaining_hours=120.0)
        ac2 = Aircraft(registration="VT-SKY", aircraft_type="Piper PA-28", base_id=b1.id, status="GROUNDED", tbo_remaining_hours=50.0)
        ac3 = Aircraft(registration="VT-AIR", aircraft_type="Diamond DA40", base_id=b2.id, status="READY", tbo_remaining_hours=200.0)
        session.add_all([ac1, ac2, ac3])
        session.commit()
        session.refresh(ac1)
        session.refresh(ac2)
        session.refresh(ac3)
        # sorties
        now = datetime.utcnow()
        sorties = [
            Sortie(sortie_number="S001", cadet_id=5, instructor_id=3, aircraft_id=ac1.id, base_id=b1.id, lesson_type="Circuit", scheduled_start=now, scheduled_end=now+timedelta(hours=1), status="SCHEDULED"),
            Sortie(sortie_number="S002", cadet_id=5, instructor_id=3, aircraft_id=ac3.id, base_id=b2.id, lesson_type="Navigation", scheduled_start=now - timedelta(hours=3), scheduled_end=now- timedelta(hours=2), status="LANDED"),
            Sortie(sortie_number="S003", cadet_id=5, instructor_id=3, aircraft_id=ac1.id, base_id=b1.id, lesson_type="Instrument", scheduled_start=now+timedelta(days=1), scheduled_end=now+timedelta(days=1, hours=1), status="RELEASED"),
            Sortie(sortie_number="S004", cadet_id=5, instructor_id=3, aircraft_id=ac1.id, base_id=b1.id, lesson_type="Takeoff", scheduled_start=now+timedelta(hours=2), scheduled_end=now+timedelta(hours=3), status="AIRBORNE"),
            Sortie(sortie_number="S005", cadet_id=5, instructor_id=3, aircraft_id=ac2.id, base_id=b1.id, lesson_type="Emergency", scheduled_start=now, scheduled_end=now+timedelta(hours=1), status="CANCELLED"),
        ]
        for s in sorties:
            session.add(s)
        session.commit()
        # training progress
        tp1 = TrainingProgress(sortie_id=2, cadet_id=5, instructor_id=3, lesson_type="Navigation", maneuver_score=4, communication_score=4, situational_awareness_score=5, remarks="Good", status="APPROVED", submitted_at=now - timedelta(hours=1), approved_by=4, approved_at=now - timedelta(minutes=30))
        tp2 = TrainingProgress(sortie_id=1, cadet_id=5, instructor_id=3, lesson_type="Circuit", maneuver_score=3, communication_score=3, situational_awareness_score=3, remarks="Needs improvement", status="SUBMITTED", submitted_at=now - timedelta(minutes=10))
        session.add(tp1)
        session.add(tp2)
        session.commit()
        # defects
        d1 = Defect(aircraft_id=ac2.id, sortie_id=5, reported_by=6, severity="HIGH", description="Oil leak", status="OPEN")
        d2 = Defect(aircraft_id=ac3.id, sortie_id=2, reported_by=3, severity="LOW", description="Loose trim", status="OPEN")
        session.add(d1)
        session.add(d2)
        session.commit()

if __name__ == '__main__':
    run_seed()
    print("Seed complete")
