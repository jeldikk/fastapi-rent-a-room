from datetime import datetime
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query, status
from fastapi.staticfiles import StaticFiles
from pydantic import AfterValidator, BaseModel, Field, field_validator

openapi_tags = [
    {
        "name": "rooms",
        "description": "Operations related to manage rooms resource"
    }
]

app = FastAPI(
    title= "Rent a Room", 
    description="Book a stay in a house or room", 
    version="1.0.0", 
    contact={"name": "jeldi enterprises ltd", "email": "jeldi@example.com"},
    openapi_tags=openapi_tags
)

class RoomQuery(BaseModel):
    search: str | None = Field(
        default=None,
        min_length=3,
        max_length=10,
        title="Search Query",
        description="Search to filter Items",
        examples=["house", "mansion", "apartment", "bedroom"]
    )

    max_price: int | None = Field(
        default=None,
        ge=10,
        le=1000,
        title="Max Allowed Price",
        description="We can allow only price search ranging from 10 to 1000",
        examples=[50, 100, 250]
    )

    @field_validator('search')
    @classmethod
    def is_funny_search(cls, search: str) -> str:
        if 'lol' in search:
            raise ValueError("search term cannot be a funny one")
        return search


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



## Use below validations and queries when using direct annotated instances for parameters
# def is_funny_search(search: str) -> str:
#     if 'lol' in search:
#         raise ValueError("search term cannot be a funny one")
#     return search

# search_query_validation = Query(min_length=3, max_length=10, title="Search Query", description="Search term to filter items")
# max_price_query_validation = Query(ge=10, le=1000)

# search_query = Annotated[str | None, search_query_validation, AfterValidator(is_funny_search)]
# max_price_query = Annotated[int | None, max_price_query_validation]


@app.get("/", status_code=status.HTTP_200_OK)
async def root():
    return {
        "message": "Welcome to Rent a Room"
    }


@app.get("/health")
async def healthcheck():
    return {"status": "healthy", "timestamp": datetime.now()}


@app.get("/rooms", 
         status_code=status.HTTP_200_OK, 
         tags=["rooms"], 
         summary="List all available rooms", 
         description="Return all rooms. Supports filtering by price and search term.", 
         response_description="A list of rooms matching the filter criteria"
        )
def get_rooms(
        params: Annotated[RoomQuery, Query()]
    ):
    properties = PROPERTIES
    if params.search:
        properties = [prop for prop in properties if params.search.casefold() in params.search.casefold()]

    if params.max_price:
        properties = [prop for prop in properties if prop['price_per_night'] <= params.max_price]

    return properties


@app.get("/rooms/{room_id}", status_code=status.HTTP_200_OK, tags=["rooms"])
def get_room_by_id(room_id: int):
    for prop in PROPERTIES:
        if prop.get("id", None) == room_id:
            return prop
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Room not found")
