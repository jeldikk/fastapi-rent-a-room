from datetime import datetime
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query, status
from fastapi.staticfiles import StaticFiles
from pydantic import AfterValidator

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

def is_funny_search(search: str) -> str:
    if 'lol' in search:
        raise ValueError("search term cannot be a funny one")
    return search


@app.get("/", status_code=status.HTTP_200_OK)
async def root():
    return {
        "message": "Welcome to Rent a Room"
    }


@app.get("/health")
async def healthcheck():
    return {"status": "healthy", "timestamp": datetime.now()}


@app.get("/rooms", status_code=status.HTTP_200_OK)
def get_rooms(
        search: Annotated[str | None, Query(min_length=3, max_length=10, title="Search Query", description="Search term to filter items"), AfterValidator(is_funny_search)] = None, 
        max_price: Annotated[int | None, Query(ge=10, le=1000)] = None
    ):
    properties = PROPERTIES
    if search:
        properties = [prop for prop in properties if search.casefold() in prop['name'].casefold()]

    if max_price:
        properties = [prop for prop in properties if prop['price_per_night'] <= max_price]

    return properties


@app.get("/rooms/{room_id}", status_code=status.HTTP_200_OK)
def get_property_by_id(room_id: int):
    for prop in PROPERTIES:
        if prop.get("id", None) == room_id:
            return prop
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")
