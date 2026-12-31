from datetime import date, datetime

from sqlalchemy import CheckConstraint, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Role(Base):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)


class Requirement(Base):
    __tablename__ = "requirements"
    __table_args__ = (
        UniqueConstraint("role_id", "name"),
        CheckConstraint("type IN ('equipment', 'access')"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    role_id: Mapped[int] = mapped_column(ForeignKey("roles.id"))
    name: Mapped[str]
    type: Mapped[str]


class Person(Base):
    __tablename__ = "people"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    role_id: Mapped[int] = mapped_column(ForeignKey("roles.id"))
    start_date: Mapped[date]


class PersonItem(Base):
    __tablename__ = "person_items"
    __table_args__ = (
        UniqueConstraint("person_id", "requirement_id"),
        CheckConstraint("status IN ('missing','assigned')"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    person_id: Mapped[int] = mapped_column(ForeignKey("people.id"))
    requirement_id: Mapped[int] = mapped_column(ForeignKey("requirements.id"))
    status: Mapped[str] = mapped_column(default="missing")


class Verification(Base):
    __tablename__ = "verifications"
    __table_args__ = (CheckConstraint("result IN ('pass', 'fail')"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    person_item_id: Mapped[int] = mapped_column(ForeignKey("person_items.id"))
    tested_by: Mapped[str]
    tested_at: Mapped[datetime]
    result: Mapped[str]
    notes: Mapped[str | None]
