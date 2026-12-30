from datetime import datetime

from fastapi import FastAPI, HTTPException, status

app = FastAPI(
    title= "Rent a Room", 
    description="Book a stay in a house or room", 
    version="1.0.0", 
    contact={"name": "jeldi enterprises ltd", "email": "jeldi@example.com"}
    )


@app.get("/", status_code=status.HTTP_200_OK)
async def root():
    return {
        "message": "Welcome to Rent a Room"
    }

# @app.get("/failing-route")
# async def failing_route():
#     raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Item not found")


@app.get("/health")
async def healthcheck():
    return {"status": "healthy", "timestamp": datetime.now()}

@app.get("/rooms", status_code=status.HTTP_200_OK)
def get_rooms():
    apartment = {
        "id": 1,
        "name": "Sunny 2-bedroom apartment",
        "price_per_night": 200,
        "bedrooms": 2,
        "bathrooms": 3
    }

    house = {
        "id": 2,
        "name": "Cozy 3-bedroom house",
        "price_per_night": 350,
        "bedrooms": 3,
        "bathrooms": 2
    }

    studio = {
        "id": 3,
        "name": "Modern studio near museum",
        "price_per_night": 150,
        "bedrooms": 1,
        "bathrooms": 1
    }

    return [apartment, house, studio]

