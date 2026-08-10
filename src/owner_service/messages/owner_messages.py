from typing import List, Optional

from adoption_agency_common.saga_manager.base_message import BaseMessage
from adoption_agency_common.types import Email
from owner_service.models.owner_models import RegisterOwnerReq, OwnerModel


class RegisterOwner(BaseMessage):
    owner: RegisterOwnerReq

class GetOwnerDetailsByEmailAddress(BaseMessage):
    email: Email

class GetAllOwners(BaseMessage):
    pass

class GetAllOwnersIn(BaseMessage):
    owner_ids: List[int]

class GetNextAvailableOwner(BaseMessage):
    pass



class GetNextAvailableOwnerResponse(BaseMessage):
    owner: Optional[OwnerModel]

class OwnerResponse(BaseMessage):
    owner: OwnerModel

class GetAllOwnersResponse(BaseMessage):
    owners: List[OwnerModel]
