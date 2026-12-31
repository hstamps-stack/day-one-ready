from datetime import date

import pytest
from sqlalchemy import create_engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import Base
from app.models import Person, PersonItem, Requirement, Role


@pytest.fixture
def db():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    engine.dispose()


def test_person_cannot_have_same_requirement_twice(db):
    role = Role(name="Case Worker")
    db.add(role)
    db.flush()
    laptop = Requirement(role_id=role.id, name="Laptop", type="equipment")
    sam = Person(name="Sam", role_id=role.id, start_date=date(2027, 1, 4))
    db.add_all([laptop, sam])
    db.flush()

    db.add(PersonItem(person_id=sam.id, requirement_id=laptop.id))
    db.add(PersonItem(person_id=sam.id, requirement_id=laptop.id))

    with pytest.raises(IntegrityError):
        db.flush()


def test_person_must_have_a_real_role(db):
    db.add(Person(name="Sam", role_id=999, start_date=date(2027, 1, 4)))

    with pytest.raises(IntegrityError):
        db.flush() 
