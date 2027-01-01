from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Person, PersonItem, Requirement, Verification


def find_problem(db: Session, person: Person, requirement: Requirement) -> str | None:
    item = db.scalar(
        select(PersonItem).where(
            PersonItem.person_id == person.id,
            PersonItem.requirement_id == requirement.id,
        )
    )
    if item is None or item.status != "assigned":
        return "Not assigned"

    latest_test = db.scalar(
        select(Verification)
        .where(Verification.person_item_id == item.id)
        .order_by(Verification.tested_at.desc(), Verification.id.desc())
        .limit(1)
    )
    if latest_test is None:
        return "Never tested"
    if latest_test.result != "pass":
        return "Failed its last test"
    return None


def check_readiness(db: Session, person: Person) -> dict:
    requirements = db.scalars(
        select(Requirement)
        .where(Requirement.role_id == person.role_id)
        .order_by(Requirement.id)
    ).all()

    reasons = []
    if not requirements:
        reasons.append({"item": None, "problem": "Role has no checklist"})
    for requirement in requirements:
        problem = find_problem(db, person, requirement)
        if problem:
            reasons.append({"item": requirement.name, "problem": problem})

    return {"person": person.name, "ready": not reasons, "reasons": reasons}
