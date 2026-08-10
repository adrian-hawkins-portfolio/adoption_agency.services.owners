from typing import List

from adoption_agency_common import BOARouter
from adoption_agency_common.fastapi_helpers.models.boa_models import BoaResponseModel
from owner_service.messages.owner_messages import RegisterOwner, OwnerResponse, GetOwnerDetailsByEmailAddress, \
    GetAllOwners, GetAllOwnersResponse
from owner_service.models.owner_models import RegisterOwnerReq, OwnerModel, Email

owner_router = BOARouter()

@owner_router.post("/create_owner")
async def create_owner(body: RegisterOwnerReq) -> BoaResponseModel[OwnerModel]:
    msg = RegisterOwner(owner=body)
    res = await owner_router.send_message(msg, res_model=OwnerResponse)
    return BoaResponseModel(response=res.owner)

@owner_router.get("/by_email/{email}")
async def get_owner_by_email(email: Email) -> BoaResponseModel[OwnerModel]:
    msg = GetOwnerDetailsByEmailAddress(email=email)
    res = await owner_router.send_message(msg, res_model=OwnerResponse)
    return BoaResponseModel(response=res.owner)

@owner_router.get("/all_owners")
async def get_all_owners() -> BoaResponseModel[List[OwnerModel]]:
    msg = GetAllOwners()
    res = await owner_router.send_message(msg, res_model=GetAllOwnersResponse)
    return BoaResponseModel(response=res.owners)
