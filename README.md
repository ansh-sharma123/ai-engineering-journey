# AI Engineering Journey

**Day 1:** `day01_async.py` compares running simulated LLM calls one by one and concurrently with `asyncio.gather`.

Run it with `python day01_async.py`.

## Day 2: Live Auction API

A FastAPI app where you can bid using REST or WebSocket.

Run it:

    cd day02_auction
    pip install -r requirements.txt
    fastapi dev main.py

## Day 3: Data Validation with Pydantic

Learning how to validate data in Python, in three steps.

1. **Manual checks:** using `type()` and `if` statements in every function, which gets repetitive.
2. **Pydantic model:** defining a `Patient` schema once and reusing it, with automatic type validation.
3. **Field rules:** adding constraints and metadata with `Field` and `Annotated`.

## What the Patient model checks

- `name`: up to 50 characters
- `email`: valid email format (`EmailStr`)
- `linkedin_url`: valid URL (`AnyUrl`)
- `age`: greater than 0 and less than 110
- `weight`: greater than 0
- `allergies`: optional list of strings
- `contact_details`: dictionary of strings

## Setup

    pip install "pydantic[email]"
