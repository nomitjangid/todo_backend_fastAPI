from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import init_db
from app.api.routes import tasks, extract

app = FastAPI(
    title="Todo App API",
    description="A todo application with AI-powered task extraction",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(tasks.router, prefix="/api")
app.include_router(extract.router, prefix="/api")

@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    init_db()
    print("Database initialized successfully!")

@app.get("/")
def read_root():
    return {"message": "Todo App API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
    return {"status": "healthy"}