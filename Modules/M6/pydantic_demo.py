from typing import Any, Optional

from fastapi import FastAPI, HTTPException, Query
from scalar_fastapi import get_scalar_api_reference

from schemas import (
    Shipment,
    ShipmentCreate,
    ShipmentRead,
    ShipmentCreatedResponse,
    ShipmentStatus,
)

app = FastAPI()

# ---- PREDEFINED IN-MEMORY DATABASE ----
shipments = {
    12701: {
        "weight": 0.6,
        "content": "glassware",
        "destination": 11001,
        "client_info": "Alice",
        "status": "placed"
    },
    12702: {
        "weight": 2.3,
        "content": "books",
        "destination": 11002,
        "client_info": "Bob",
        "status": "shipped"
    },
    12703: {
        "weight": 1.1,
        "content": "electronics",
        "destination": 11003,
        "client_info": "Charlie",
        "status": "delivered"
    },
    12704: {
        "weight": 3.5,
        "content": "furniture",
        "destination": 11004,
        "client_info": "David",
        "status": "in_transit"
    },
    12705: {
        "weight": 0.9,
        "content": "clothing",
        "destination": 11005,
        "client_info": "Eva",
        "status": "returned"
    },
    12706: {
        "weight": 4.0,
        "content": "appliances",
        "destination": 11006,
        "client_info": "Frank",
        "status": "placed"
    },
    12707: {
        "weight": 1.8,
        "content": "toys",
        "destination": 11007,
        "client_info": "Grace",
        "status": "out_for_delivery"
    }
}
# ---------------------------------------


@app.get("/shipment/latest", response_model=ShipmentRead)
def get_latest_shipment():
    shipment_id = max(shipments.keys())
    return shipments[shipment_id]


@app.get("/shipment/{id}", response_model=ShipmentRead)
def get_shipment(id: int):
    if id not in shipments:
        raise HTTPException(status_code=404, detail="Given id doesn't exist!")
    return shipments[id]


# CREATE SHIPMENT
@app.post("/shipment", response_model=ShipmentCreatedResponse)
def submit_shipment(body: ShipmentCreate):
    new_id = max(shipments.keys()) + 1

    shipments[new_id] = {
        "weight": body.weight,
        "content": body.content,
        "destination": body.destination,
        "client_info": body.client_info,
        "status": body.status.value
    }

    return {
        "id": new_id,
        "shipment": shipments[new_id]
    }


# PATCH using query parameters (no body)
@app.patch("/shipment/update/{id}", response_model=ShipmentRead)
def update_shipment(
    id: int,
    content: Optional[str] = Query(None, max_length=20),
    weight: Optional[float] = Query(None, ge=0.1, le=25),
    destination: Optional[int] = None,
    client_info: Optional[str] = None,
    status: Optional[ShipmentStatus] = None
):
    if id not in shipments:
        raise HTTPException(status_code=404, detail="Given id doesn't exist!")

    if content is not None:
        shipments[id]["content"] = content

    if weight is not None:
        shipments[id]["weight"] = weight

    if destination is not None:
        shipments[id]["destination"] = destination

    if client_info is not None:
        shipments[id]["client_info"] = client_info

    if status is not None:
        shipments[id]["status"] = status.value

    return shipments[id]


@app.delete("/shipment")
def delete_shipment(id: int) -> dict:
    if id not in shipments:
        raise HTTPException(status_code=404, detail="Given id doesn't exist!")
    del shipments[id]
    return {"detail": f"Shipment with id {id} has been deleted."}



# Scalar docs
@app.get("/scalar", include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API",
    )
