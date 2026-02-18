from typing import Any

from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference


app = FastAPI()

# localhost:8000/shipment/latest
# this endpoint is for getting the latest shipment
# Its always best to run the string path in the beginning of the path, otherwise it will be create error
# for the path parameter endpoint, because it will try to match the string path with the path parameter
# and it will create error for the path parameter endpoint. So always run the string path in the
# beginning of the path.
@app.get("/shipment/latest")
def get_latest_shipment() -> dict[str, Any]:
    return {
        "id": 123,
        "weight": 1.2,
        "content": "wooden table",
        "status": "placed"
    }

#    path parameter 👇
@app.get("/shipment/{id}")
def get_shipment(id: int) -> dict[str, Any]:
    # type hint of id 👆 
    # used for validation
    return {
        "id": id,
        "weight": 1.2,
        "content": "wooden table",
        "status": "in transit"
    }



# Scalar API Documentation
@app.get("/scalar", include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API",
    )