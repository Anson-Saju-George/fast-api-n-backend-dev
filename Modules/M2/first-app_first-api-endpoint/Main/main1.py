from fastapi import FastAPI

shipment_app = FastAPI()


@shipment_app.get("/shipment")

def get_shipment():
    return {
        "content": "Books",
        "status": "In transit",
    }

