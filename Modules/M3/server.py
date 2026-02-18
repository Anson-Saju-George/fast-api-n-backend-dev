from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

app = FastAPI()

# localhost:8000/shipment
@app.get("/shipment")

def get_shipment():
    return {
        "content": "Books",
        "status": "In transit",
    }

# localhost:8000/scalar
@app.get("/scalar")
def get_scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API",
    ) 