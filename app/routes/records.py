from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.utils.jwt_handler import get_current_user
from app.models.record import MedicalRecord
from app.schemas.record import RecordCreate

router = APIRouter(prefix="/records", tags=["Medical Records"])


@router.post("/")
def create_record(
    data: RecordCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    if user.role != "doctor":
        raise HTTPException(status_code=403, detail="Only doctors can add records")

    record = MedicalRecord(**data.dict())
    db.add(record)
    db.commit()
    return {"message": "Medical record added"}


@router.get("/patient/{patient_id}")
def get_patient_records(
    patient_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return db.query(MedicalRecord).filter(
        MedicalRecord.patient_id == patient_id
    ).all()
