from enum import Enum

from pydantic import BaseModel

from adoption_agency_common.types import PhoneNumber, Email

class InspectorStatus(str, Enum):
    available = "available"
    pending = "pending"
    failed = "failed"
    passed = "passed"

class AddressModel(BaseModel):
    street_address: str
    model_config = {"from_attributes": True}

class OwnerModel(BaseModel):
    id: int
    name: str
    phone_number: PhoneNumber
    email_address: Email
    address: AddressModel
    inspector_status: InspectorStatus

    model_config = {"from_attributes": True}

class RegisterOwnerReq(BaseModel):
    name: str
    phone_number: PhoneNumber
    email_address: Email
    street_address: str
