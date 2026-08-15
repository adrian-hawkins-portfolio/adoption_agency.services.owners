from sqlalchemy import select, insert
from sqlalchemy.orm import joinedload

from adoption_agency_common.database import session_local
from adoption_agency_common.saga_manager.base_saga import SagaBase
from adoption_agency_common.saga_manager.decorators import saga, handle
from owner_service.dto.address import Address
from owner_service.dto.owner import Owner, InspectorStatus
from owner_service.messages.owner_messages import RegisterOwner, OwnerResponse, GetOwnerDetailsByEmailAddress, \
    GetAllOwners, GetAllOwnersResponse, GetAllOwnersIn, GetNextAvailableOwner, GetNextAvailableOwnerResponse
from owner_service.models.owner_models import OwnerModel



@saga
class OwnerSaga(SagaBase):

    @handle(RegisterOwner)
    async def register_owner(self, msg: RegisterOwner) -> None:
        async with session_local() as session:
            address = await Address.get_or_create(session, msg.owner.street_address)
            stmt = insert(Owner).values(
                    name=msg.owner.name,
                    phone_number=msg.owner.phone_number,
                    email_address=msg.owner.email_address,
                    address_id=address.id
                ).returning(Owner)

            result = await session.execute(stmt)
            owner = result.scalar_one()
            await session.commit()

            resp_msg = OwnerResponse(owner=OwnerModel.model_validate(owner), headers=msg.headers)
            await self.send_message(resp_msg)

    @handle(GetOwnerDetailsByEmailAddress)
    async def get_owner_by_email_address(self, msg: RegisterOwner) -> None:
        async with session_local() as session:
            stmt = (
                select(Owner)
                .join(Owner.address)
                .where(Owner.email_address == msg.email)
            )

            result = await session.execute(stmt)
            owner = result.unique().scalar_one_or_none()

            resp_msg = OwnerResponse(owner=OwnerModel.model_validate(owner), headers=msg.headers)
            await self.send_message(resp_msg)

    @handle(GetAllOwners)
    async def get_all_owners(self, msg: GetAllOwners) -> None:
        async with session_local() as session:
            stmt = select(Owner).join(Owner.address)
            result = await session.execute(stmt)
            owners = result.scalars().all()

            resp_msg = GetAllOwnersResponse(owners=[OwnerModel.model_validate(owner) for owner in owners], headers=msg.headers)
            await self.send_message(resp_msg)

    @handle(GetAllOwnersIn)
    async def get_all_owners_in(self, msg: GetAllOwnersIn) -> None:
        async with session_local() as session:
            stmt = select(Owner).where(Owner.id.in_(msg.owner_ids))
            result = await session.execute(stmt)
            owners = result.scalars().all()

            resp_msg = GetAllOwnersResponse(owners=[OwnerModel.model_validate(owner) for owner in owners],
                                            headers=msg.headers)
            await self.send_message(resp_msg)

    @handle(GetNextAvailableOwner)
    async def get_next_available_owner(self, msg: GetNextAvailableOwner) -> None:
        async with session_local() as session:
            stmt = (
                select(Owner)
                .where(Owner.inspector_status == InspectorStatus.available)
                .order_by(Owner.created_at.asc())
                .limit(1)
            )
            result = await session.execute(stmt)
            owner = result.unique().scalar_one_or_none()

            resp_msg = GetNextAvailableOwnerResponse(owner=OwnerModel.model_validate(owner) if owner else None,
                                                     headers=msg.headers)
            await self.send_message(resp_msg)