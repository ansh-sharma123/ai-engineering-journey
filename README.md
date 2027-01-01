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



## Day 4: Containerization with Docker

Learning the basics of packaging an app so it runs the same way on different machines.

## Key concepts

- **Dockerfile:** instructions for building an image
- **Image:** a package containing the app and its dependencies
- **Container:** a running copy of an image
- **Port mapping:** connects a port on your computer to one inside the container

## Basic commands

    docker build -t my-app .            # build an image
    docker run -p 8000:8000 my-app      # run a container
    docker ps                           # list running containers
    docker stop <container-id>          # stop a container

The build command needs a `Dockerfile` in the current folder.

## Next

SQL basics with PostgreSQL.
