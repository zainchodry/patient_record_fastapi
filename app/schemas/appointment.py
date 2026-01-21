from pydantic import BaseModel
from datetime import datetime

class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    date: datetime

class AppointmentOut(AppointmentCreate):
    id: int
    status: str
