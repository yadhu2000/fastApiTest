from database import SessionLocal
from database import engine
from sqlalchemy.orm import Session
from fastapi import FastAPI, Depends, Query, Path
import models
import schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Interview App")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post('/contact-submission')
def create_contact(request_payload: schemas.ContactFormData, db: Session = Depends(get_db)):
    contact = models.ContactFormSubmission(**request_payload.model_dump())
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact
