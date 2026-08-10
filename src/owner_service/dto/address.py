from sqlalchemy.ext.asyncio import AsyncSession

from adoption_agency_common import BaseModel
from sqlalchemy import String, UniqueConstraint, select
from sqlalchemy.orm import Mapped, mapped_column, relationship



class Address(BaseModel):
    __tablename__ = "address"
    __table_args__ = (
        UniqueConstraint("street_address", name="uq_address_street_address"),
        {"schema": "owner"},
    )

    street_address: Mapped[str] = mapped_column(String, nullable=False)

    @classmethod
    async def get_or_create(cls, session: AsyncSession, street_address: str) -> "Address":
        stmt = select(cls).where(cls.street_address == street_address)
        existing = await session.scalar(stmt)
        if existing:
            return existing

        address = cls(street_address=street_address)
        session.add(address)
        await session.flush()
        return address