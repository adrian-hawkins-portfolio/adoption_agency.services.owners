from create_tables import create_tables
from adoption_agency_common import BaseModel
from owner_service.dto.address import Address
from owner_service.dto.owner import Owner


if __name__ == "__main__":
    create_tables(BaseModel)