from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.v1.routes.health import router as health_router

from app.api.v1.endpoints.conversations import router as conversations_router
from app.api.v1.endpoints.data_upload import router as data_upload_router

from sqlalchemy import select

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Agentic AI powered Marketing Analytics Platform"
)


# Allow our React frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(
    health_router,
    prefix="/api/v1",
    tags=["Health"]
)

# Register API routes
app.include_router(
    conversations_router,
    prefix="/api/v1/conversations",
    tags=["Conversations"]
)



app.include_router(
    data_upload_router,
    prefix="/api/v1/data",
    tags=["Data Upload"],
)

@app.get("/")
def root():

    return {
        "message": "Welcome to LTROI Studio API",
        "docs": "/docs"
    }



