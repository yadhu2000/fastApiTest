from sqlalchemy import Column, Integer, String, Date, Text
from database import Base


class ContactFormSubmission(Base):
    __tablename__ = "Contact Form Submissions"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    Email = Column(String)
    Message = Column(String)
