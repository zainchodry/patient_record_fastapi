from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class PatientProfile(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    phone = Column(String)
    address = Column(String)
    blood_group = Column(String)
