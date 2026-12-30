import logging
from datetime import datetime

from fastapi import FastAPI, HTTPException, status

app = FastAPI(
    title= "Rent a Room", 
    description="Book a stay in a house or room", 
    version="1.0.0", 
    contact={"name": "jeldi enterprises ltd", "email": "jeldi@example.com"}
    )

logging.basicConfig(format="%(asctime)s: %(message)s", level=logging.INFO, datefmt="%H:%M:%S")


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
