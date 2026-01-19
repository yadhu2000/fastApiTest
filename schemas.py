from pydantic import BaseModel, field_validator


class ContactFormData(BaseModel):
    name: str
    Email: str
    Message: str
