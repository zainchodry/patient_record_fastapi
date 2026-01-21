from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.utils.jwt_handler import get_current_user
from app.models.appointment import Appointment
from app.schemas.appointment import AppointmentCreate, AppointmentOut

router = APIRouter(prefix="/appointments", tags=["Appointments"])


@router.post("/", response_model=AppointmentOut)
def book_appointment(
    data: AppointmentCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    appointment = Appointment(**data.dict())
    db.add(appointment)
    db.commit()
    db.refresh(appointment)
    return appointment


@router.get("/")
def list_appointments(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    if user.role == "doctor":
        return db.query(Appointment).filter(
            Appointment.doctor_id == user.id
        ).all()

    return db.query(Appointment).all()
