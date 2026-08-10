from adoption_agency_common.saga_manager.base_saga import SagaBase
from adoption_agency_common.saga_manager.decorators import saga, handle
from owner_service.messages.owner_messages import OwnerResponse, GetAllOwnersResponse


@saga
class OwnerHttpSaga(SagaBase):
    @handle(OwnerResponse)
    async def owner_http_response(self, msg: OwnerResponse) -> None:
        await self.send_response(msg)

    @handle(GetAllOwnersResponse)
    async def get_all_owners_res(self, msg: GetAllOwnersResponse) -> None:
        await self.send_response(msg)