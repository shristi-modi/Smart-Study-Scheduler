# app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine
from app import models
from app.routers import users, study, auth, ml
# 1. Create database tables
models.Base.metadata.create_all(bind=engine)

# 2. Create the FastAPI app instance
app = FastAPI(
    title="Smart Study Scheduler API",
    description="API for a smart study scheduling application with spaced repetition.",
    version="1.0.0",
)

# 3. Define allowed origins for CORS
origins = [
    "http://localhost:5173", # The address of your Vue frontend
]

# 4. Add the CORS middleware to the app
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 5. Include the routers in the app
app.include_router(users.router)
app.include_router(study.router)
app.include_router(auth.router)
app.include_router(ml.router)

# 6. Define the root endpoint
@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Welcome to the Smart Study Scheduler API!"}