from database import Base
from sqlalchemy.types import String, Boolean
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Mapped, mapped_column

class Contact(Base):
    __tablename__ = 'contacts'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    phone: Mapped[str] = mapped_column(String(25))
    email: Mapped[str] = mapped_column(String(125))
    favourite: Mapped[bool] = mapped_column(Boolean, default=False)

class ContactCreate(BaseModel):
    name: str
    phone: str
    email: str

class ContactPatch(BaseModel):
    name: str | None = None
    phone: str | None = None
    email: str | None = None
    favourite: bool | None = None

class ContactResponse(ContactCreate):
    id: int
    favourite: bool
