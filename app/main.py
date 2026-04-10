from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import items

app = FastAPI(
    title="My FastAPI App",
    description="A production-ready FastAPI project",
    version="1.0.0",
)

# Allow CORS (adjust origins for production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(items.router, prefix="/items", tags=["items"])

@app.get("/")
def root():
    return {"message": "FastAPI is running 🚀"} 