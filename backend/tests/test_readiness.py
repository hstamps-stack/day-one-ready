from datetime import date, datetime

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.database import Base
from app.main import app, get_db
from app.models import Person, PersonItem, Requirement, Role, Verification


@pytest.fixture
def db():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    engine.dispose()


@pytest.fixture
def client(db):
    app.dependency_overrides[get_db] = lambda: db
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def sam(db):
    role = Role(name="Case Worker")
    db.add(role)
    db.flush()
    person = Person(name="Sam", role_id=role.id, start_date=date(2027, 1, 4))
    db.add(person)
    db.flush()
    return person


@pytest.fixture
def laptop(db, sam):
    requirement = Requirement(role_id=sam.role_id, name="Laptop", type="equipment")
    db.add(requirement)
    db.flush()
    return requirement


def assign(db, person, requirement):
    item = PersonItem(
        person_id=person.id, requirement_id=requirement.id, status="assigned"
    )
    db.add(item)
    db.flush()
    return item


def record_test(db, item, result, day):
    db.add(
        Verification(
            person_item_id=item.id,
            tested_by="Tester",
            tested_at=datetime(2027, 1, day),
            result=result,
        )
    )
    db.flush()


def get_readiness(client, person):
    return client.get(f"/people/{person.id}/readiness").json()


def test_missing_item_is_not_ready(client, sam, laptop):
    body = get_readiness(client, sam)

    assert body["ready"] is False
    assert body["reasons"] == [{"item": "Laptop", "problem": "Not assigned"}]


def test_untested_item_is_not_ready(client, db, sam, laptop):
    assign(db, sam, laptop)

    body = get_readiness(client, sam)

    assert body["ready"] is False
    assert body["reasons"] == [{"item": "Laptop", "problem": "Never tested"}]


def test_pass_after_fail_is_ready(client, db, sam, laptop):
    item = assign(db, sam, laptop)
    record_test(db, item, "fail", day=1)
    record_test(db, item, "pass", day=2)

    body = get_readiness(client, sam)

    assert body["ready"] is True
    assert body["reasons"] == []


def test_fail_after_pass_is_not_ready(client, db, sam, laptop):
    item = assign(db, sam, laptop)
    record_test(db, item, "pass", day=1)
    record_test(db, item, "fail", day=2)

    body = get_readiness(client, sam)

    assert body["ready"] is False
    assert body["reasons"] == [{"item": "Laptop", "problem": "Failed its last test"}]


def test_role_without_checklist_is_not_ready(client, sam):
    body = get_readiness(client, sam)

    assert body["ready"] is False
    assert body["reasons"] == [{"item": None, "problem": "Role has no checklist"}]


def test_unknown_person_returns_404(client):
    response = client.get("/people/999/readiness")

    assert response.status_code == 404


def test_people_list_shows_status(client, sam, laptop):
    response = client.get("/people")

    assert response.status_code == 200
    assert response.json() == [
        {"id": sam.id, "name": "Sam", "start_date": "2027-01-04", "ready": False}
    ]
