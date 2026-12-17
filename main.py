from fastapi import FastAPI 
from database.database import Base , engine
from database import models
from routers import auth , applications

 
app = FastAPI(
    title="Job Application Tracker API"
)

Base.metadata.create_all(bind = engine)

@app.get("/")
async def hello():
    return {
        "message" : "Job Application Tracler API is running"
    }

app.include_router(auth.router)
app.include_router(applications.router)