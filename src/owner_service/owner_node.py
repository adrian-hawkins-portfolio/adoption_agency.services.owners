from adoption_agency_common import BOAFastApi
from adoption_agency_common.saga_manager.saga_node import SagaNode
from owner_service.messages.owner_messages import OwnerResponse
from owner_service.sagas.owner_saga import OwnerSaga

handlers = [
    OwnerSaga
]

outgoing_messages = [
    OwnerResponse
]

app = BOAFastApi(SagaNode(handlers=handlers, outgoing_messages=outgoing_messages))
def main():
    app.run(port=8081)

if __name__ == "__main__":
    main()