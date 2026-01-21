from pydantic import BaseModel

class PatientCreate(BaseModel):
    phone: str
    address: str
    blood_group: str

class PatientOut(PatientCreate):
    id: int
