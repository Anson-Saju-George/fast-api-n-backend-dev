from enum import Enum
from pydantic import BaseModel, Field
from random import randint


def get_random_destination() -> int:
    return randint(11000, 11999)


class ShipmentStatus(str, Enum):
    placed = "placed"
    in_transit = "in_transit"
    shipped = "shipped"
    out_for_delivery = "out_for_delivery"
    delivered = "delivered"
    returned = "returned"


# base shared model
class Shipment(BaseModel):
    content: str = Field(max_length=20)
    weight: float = Field(..., ge=0.1, le=25)
    destination: int = Field(default_factory=get_random_destination)
    client_info: str


# create input
class ShipmentCreate(Shipment):
    status: ShipmentStatus = ShipmentStatus.placed


# read output
class ShipmentRead(Shipment):
    status: ShipmentStatus


# response after creating
class ShipmentCreatedResponse(BaseModel):
    id: int
    shipment: ShipmentRead
