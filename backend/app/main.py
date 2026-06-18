from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import auth, sorties, aircraft, defects, training_progress, audit_logs
from app.db.database import init_db

app = FastAPI(title="AIRMAN Skynet - Flight Ops Module")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(sorties.router, prefix="/sorties", tags=["sorties"])
app.include_router(aircraft.router, prefix="/aircraft", tags=["aircraft"])
from app.api.routes import aircraft_list
app.include_router(aircraft_list.router, prefix="/aircraft", tags=["aircraft"])
app.include_router(defects.router, prefix="/defects", tags=["defects"])
app.include_router(training_progress.router, prefix="/training-progress", tags=["training_progress"])
app.include_router(audit_logs.router, prefix="/audit-logs", tags=["audit_logs"])
from app.api.routes import users
app.include_router(users.router, prefix="/users", tags=["users"])
from app.api.routes import training_progress_create
app.include_router(training_progress_create.router, prefix="/training-progress", tags=["training_progress"])
