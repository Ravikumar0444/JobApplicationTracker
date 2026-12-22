from fastapi import FastAPI 
from database.database import Base , engine
from database import models
from routers import auth , applications
from fastapi.middleware.cors import CORSMiddleware

 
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

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)