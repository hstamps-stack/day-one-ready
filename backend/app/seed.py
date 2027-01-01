from datetime import date, datetime

from sqlalchemy import select

from app.database import SessionLocal
from app.models import Person, PersonItem, Requirement, Role, Verification

CHECKLIST = [
    ("Laptop", "equipment"),
    ("Email", "access"),
    ("Printer", "access"),
    ("Case database", "access"),
]


def seed():
    with SessionLocal() as db:
        if db.scalar(select(Role)):
            print("Data already exists, nothing added")
            return

        role = Role(name="Case Worker")
        db.add(role)
        db.flush()

        requirements = [
            Requirement(role_id=role.id, name=name, type=kind)
            for name, kind in CHECKLIST
        ]
        sam = Person(name="Sam Sample", role_id=role.id, start_date=date(2027, 1, 4))
        riley = Person(name="Riley Demo", role_id=role.id, start_date=date(2027, 1, 4))
        db.add_all([*requirements, sam, riley])
        db.flush()

        for requirement in requirements:
            item = PersonItem(
                person_id=riley.id, requirement_id=requirement.id, status="assigned"
            )
            db.add(item)
            db.flush()
            db.add(
                Verification(
                    person_item_id=item.id,
                    tested_by="Demo Tester",
                    tested_at=datetime(2026, 12, 30, 9, 0),
                    result="pass",
                )
            )

        db.commit()
        print("Added sample data")


if __name__ == "__main__":
    seed()
