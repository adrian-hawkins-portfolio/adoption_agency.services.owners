import json
from typing import List

from adoption_agency_common import BOAFastApi
from adoption_agency_common.fastapi_helpers.models.boa_models import BoaResponseModel
from adoption_agency_common.saga_manager.saga_node import SagaNode
from owner_service.http_sagas.owner_http_saga import OwnerHttpSaga
from owner_service.messages.owner_messages import RegisterOwner, GetAllOwners, GetOwnerDetailsByEmailAddress
from owner_service.models.owner_models import OwnerModel
from owner_service.routes.owner_route import owner_router

handlers = [
    OwnerHttpSaga
]


outgoing_messages = [
    RegisterOwner,
    GetOwnerDetailsByEmailAddress,
    GetAllOwners
]

app = BOAFastApi(SagaNode(handlers=handlers, outgoing_messages=outgoing_messages))
app.include_router(
    owner_router,
    prefix="/owner",
    tags=["owner"]
)
def main():
    app.run(port=8084)


if __name__ == "__main__":
    main()