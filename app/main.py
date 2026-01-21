from fastapi import FastAPI
from app.routes import user, patients, appointments, records, notifications
from app.database import *
from app.config import settings

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)

app.include_router(user.router)
app.include_router(patients.router)
app.include_router(appointments.router)
app.include_router(records.router)
app.include_router(notifications.router)
