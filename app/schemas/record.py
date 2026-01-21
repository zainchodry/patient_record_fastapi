from pydantic import BaseModel

class RecordCreate(BaseModel):
    patient_id: int
    diagnosis: str
    prescription: str
