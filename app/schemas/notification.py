from pydantic import BaseModel

class NotificationOut(BaseModel):
    id: int
    title: str
    message: str
    is_read: bool
