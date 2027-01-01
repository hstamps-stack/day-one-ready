from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Person
from app.readiness import check_readiness

app = FastAPI(title="Day-One Ready")


def get_db():
    with SessionLocal() as session:
        yield session


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/people/{person_id}/readiness")
def person_readiness(person_id: int, db: Annotated[Session, Depends(get_db)]):
    person = db.get(Person, person_id)
    if person is None:
        raise HTTPException(status_code=404, detail="Person not found")
    return check_readiness(db, person)


@app.get("/people")
def list_people(db: Annotated[Session, Depends(get_db)]):
    people = db.scalars(select(Person).order_by(Person.start_date, Person.name)).all()
    return [
        {
            "id": person.id,
            "name": person.name,
            "start_date": person.start_date,
            "ready": check_readiness(db, person)["ready"],
        }
        for person in people
    ]
