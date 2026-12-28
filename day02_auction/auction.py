import asyncio
from pydantic import BaseModel

auction = {"item":"Vintage camera", "price": 100, "leader": None}
lock = asyncio.Lock()
class Bid(BaseModel):
    user : str
    amount : int
async def apply_bid(bid: Bid):
    async with lock:
        if bid.amount <= auction["price"]:
            raise ValueError("Bid too low")
        auction.update(price=bid.amount, leader=bid.user)
        return dict(auction)