from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/search")
def search_halls(location: str = None, capacity: int = None, max_price: int = None, date: str = None):
    # For demo purposes, just echo back the query parameters
    return {
        "location": location,
        "capacity": capacity,
        "max_price": max_price,
        "date": date
    }