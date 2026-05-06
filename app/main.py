from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routes import profiles, jobs, tasks

app = FastAPI(title="Career Agent API")

# Create database tables
Base.metadata.create_all(bind=engine)

# Connect routers
app.include_router(profiles.router)
app.include_router(jobs.router)
app.include_router(tasks.router)


@app.get("/")
def root():
    return {"message": "Career Agent API is running"}


@app.get("/debug-routes")
def debug_routes():
    return [route.path for route in app.routes]
