from enum import Enum

from adoption_agency_common import BaseModel

from sqlalchemy import String, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from owner_service.dto.address import Address


class InspectorStatus(str, Enum):
    available = "available"
    pending = "pending"
    failed = "failed"
    passed = "passed"

class Owner(BaseModel):
    __tablename__ = "owner"
    __table_args__ = {"schema": "owner"}

    name: Mapped[str] = mapped_column(String(100), nullable=False)
    phone_number: Mapped[str] = mapped_column(String, nullable=False)
    email_address: Mapped[str] = mapped_column(String, nullable=False)

    inspector_status: Mapped[InspectorStatus] = mapped_column(
        SQLEnum(InspectorStatus, name="inspector_status"),
        nullable=False,
        default=InspectorStatus.available,
    )

    address_id: Mapped[int] = mapped_column(
        ForeignKey("owner.address.id"), nullable=False
    )
    address: Mapped[Address] = relationship("Address", lazy="joined")
