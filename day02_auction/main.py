
from fastapi import FastAPI, HTTPException
from auction import Bid, auction, apply_bid
from ws import router

app = FastAPI()

# Register WebSocket router
app.include_router(router)


# Home endpoint
@app.get("/")
async def home():
    return {
        "message": "Welcome to the Online Auction System!",
        "status": "Running successfully"
    }


# Get current auction details
@app.get("/auction")
async def get_auction():
    return auction


# Place a new bid
@app.post("/bids")
async def place_bid(bid: Bid):
    try:
        return await apply_bid(bid)

    except ValueError as e:
        raise HTTPException(
            status_code=409,
            detail=str(e)
        )
