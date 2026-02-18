from typing import Any

from fastapi import FastAPI, HTTPException
from scalar_fastapi import get_scalar_api_reference


app = FastAPI()

shipments = {
    12701: {"weight": .6, "content": "glassware", "status": "placed"},
    12702: {"weight": 2.3, "content": "books", "status": "shipped"},
    12703: {"weight": 1.1, "content": "electronics", "status": "delivered"},
    12704: {"weight": 3.5, "content": "furniture", "status": "in transit"},
    12705: {"weight": .9, "content": "clothing", "status": "returned"},
    12706: {"weight": 4.0, "content": "appliances", "status": "processing"},
    12707: {"weight": 1.8, "content": "toys", "status": "placed"},
}

# localhost:8000/shipment/latest
# this endpoint is for getting the latest shipment
# Its always best to run the string path in the beginning of the path, otherwise it will be create error
# for the path parameter endpoint, because it will try to match the string path with the path parameter
# and it will create error for the path parameter endpoint. So always run the string path in the
# beginning of the path.
@app.get("/shipment/latest")
def get_latest_shipment() -> dict[str, Any]:
    id = max(shipments.keys()   )
    return shipments[id]


@app.get("/shipment/{id}")
def get_shipment(id: int) -> dict[str, Any]:
    if id not in shipments:
        raise HTTPException(status_code=404, detail="Given id doesn't exist!")
    return shipments[id]

@app.post("/shipment/submit")
def submit_shipment(content: str, weight: float) -> dict[str, Any]:
    """ Demo data:
    {
        "content": "books",
        "weight": 2.3,
        "status": "shipped",
        "id": 12708
    }"""
    new_id = max(shipments.keys()) + 1
    shipments[new_id] = {
        "weight": weight,
        "content": content,
        "status": "placed"
    }
    return {"id": new_id, "shipment": shipments[new_id]}


@app.patch("/shipment/update/{id}")
def update_shipment(id: int, content: str | None = None, weight: float | None = None, status: str | None = None) -> dict[str, Any]:
    if id not in shipments:
        raise HTTPException(status_code=404, detail="Given id doesn't exist!")
    if content is not None:
        shipments[id]["content"] = content
    if weight is not None:
        shipments[id]["weight"] = weight
    if status is not None:
        shipments[id]["status"] = status
    return shipments[id]



# Scalar API Documentation
@app.get("/scalar", include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API",
    )