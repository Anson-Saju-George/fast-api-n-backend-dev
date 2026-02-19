from typing import Optional

from fastapi import FastAPI, HTTPException
from scalar_fastapi import get_scalar_api_reference

from .schemas import (
    ShipmentCreate,
    ShipmentRead,
    ShipmentStatus,
)

from .database import shipments, save

app = FastAPI()


# ---------------- GET ----------------

@app.get("/shipment/latest", response_model=ShipmentRead)
def get_latest_shipment():
    shipment_id = max(shipments.keys())
    return shipments[shipment_id]


@app.get("/shipment/{id}", response_model=ShipmentRead)
def get_shipment(id: int):
    if id not in shipments:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return shipments[id]


# ---------------- CREATE ----------------

@app.post("/shipment", response_model=dict)
def submit_shipment(shipment: ShipmentCreate):
    new_id = max(shipments.keys()) + 1 if shipments else 1

    shipments[new_id] = {
        **shipment.model_dump(),
        "id": new_id,
        "status": "placed",
    }

    save()

    return {"id": new_id}


# ---------------- PATCH (BODY VERSION — from your screenshot) ----------------

@app.patch("/shipment", response_model=ShipmentRead)
def update_shipment(id: int, body: ShipmentCreate):
    if id not in shipments:
        raise HTTPException(status_code=404, detail="Shipment not found")

    shipments[id].update(body.model_dump(exclude_none=True))

    save()

    return shipments[id]


# ---------------- DELETE ----------------

@app.delete("/shipment")
def delete_shipment(id: int):
    if id not in shipments:
        raise HTTPException(status_code=404, detail="Shipment not found")

    del shipments[id]
    save()

    return {"detail": f"Shipment {id} deleted"}


# ---------------- SCALAR DOCS ----------------

@app.get("/scalar", include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API",
    )

# ---- PREDEFINED IN-MEMORY DATABASE ----
# shipments = {
#     12701: {"weight": 0.6, "content": "glassware", "destination": 11001, "client_info": "Alice", "status": "placed"},
#     12702: {"weight": 2.3, "content": "books", "destination": 11002, "client_info": "Bob", "status": "shipped"},
#     12703: {"weight": 1.1, "content": "electronics", "destination": 11003, "client_info": "Charlie", "status": "delivered"},
#     12704: {"weight": 3.5, "content": "furniture", "destination": 11004, "client_info": "David", "status": "in_transit"},
#     12705: {"weight": 0.9, "content": "clothing", "destination": 11005, "client_info": "Eva", "status": "returned"},
#     12706: {"weight": 4.0, "content": "appliances", "destination": 11006, "client_info": "Frank", "status": "placed"},
#     12707: {"weight": 1.8, "content": "toys", "destination": 11007, "client_info": "Grace", "status": "out_for_delivery"}
# }
# ---------------------------------------
