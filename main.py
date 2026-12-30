from datetime import datetime

from fastapi import FastAPI, HTTPException, status
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title= "Rent a Room", 
    description="Book a stay in a house or room", 
    version="1.0.0", 
    contact={"name": "jeldi enterprises ltd", "email": "jeldi@example.com"}
)

PROPERTIES = [
    {
        "id": 1,
        "kind": "apartment",
        "name": "Sunny 2-bedroom apartment",
        "price_per_night": 200,
        "bedrooms": 2,
        "bathrooms": 3
    },
    {
        "id": 2,
        "kind": "house",
        "name": "Cozy 3-bedroom house",
        "price_per_night": 350,
        "bedrooms": 3,
        "bathrooms": 2
    },
    {
        "id": 3,
        "kind": "studio",
        "name": "Modern studio near museum",
        "price_per_night": 150,
        "bedrooms": 1,
        "bathrooms": 1
    }
]

app.mount("/assets", StaticFiles(directory="assets"), name="assets")


@app.get("/", status_code=status.HTTP_200_OK)
async def root():
    return {
        "message": "Welcome to Rent a Room"
    }


@app.get("/health")
async def healthcheck():
    return {"status": "healthy", "timestamp": datetime.now()}


@app.get("/rooms", status_code=status.HTTP_200_OK)
def get_rooms():
    return PROPERTIES


@app.get("/rooms/{room_id}", status_code=status.HTTP_200_OK)
def get_property_by_id(room_id: int):
    for prop in PROPERTIES:
        if prop.get("id", None) == room_id:
            return prop
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")
