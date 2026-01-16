from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.routers import auth, tickets, stats
from app.database import engine
from app import models

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    yield
    # Shutdown
    await engine.dispose()

app = FastAPI(
    title="Kiwi Ticketing System API",
    version="0.1.0",
    description="Backend API for the Kiwi ticketing system.",
    lifespan=lifespan
)

# Configure CORS
origins = [
    "http://localhost:5173",  # Client dev server
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(tickets.router)
app.include_router(stats.router)

@app.get("/")
async def root():
    return {"message": "Welcome to Kiwi Backend API"}
