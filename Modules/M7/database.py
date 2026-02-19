import json
from pathlib import Path

# load JSON relative to project root
DATA_PATH = Path("shipments.json")

shipments = {}

# Load existing data
if DATA_PATH.exists():
    with open(DATA_PATH, "r") as json_file:
        data = json.load(json_file)
        for shipment in data:
            shipments[shipment["id"]] = shipment


def save():
    with open(DATA_PATH, "w") as json_file:
        json.dump(list(shipments.values()), json_file, indent=2)
