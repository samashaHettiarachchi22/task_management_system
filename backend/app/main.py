from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.task_routes import router
from app.utils.database import engine, Base
from app.utils.response import ResponseMessages

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Management API",
    description="A task management system with CRUD operations",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api", tags=["tasks"])

@app.get("/")
def root():
    return {"message": ResponseMessages.API_RUNNING}

@app.get("/health")
def health_check():
    return {"status": "healthy"}