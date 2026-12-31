from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.receipts import router as receipts_router
from app.api.v1.auth import router as auth_router, engine
from app.api.v1.store import router as store_router
from app.models import models

# Create database tables automatically
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CareSmart AI API",
    description="HSA/FSA Pattern Recognition, Fraud Detection & WebAuthn Security Engine",
    version="1.0.0",
    docs_url="/docs",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routers
app.include_router(receipts_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")      # Endpoint: /api/v1/auth
app.include_router(store_router, prefix="/api/v1")     # Endpoint: /api/v1/store

@app.get("/", tags=["Health Check"])
async def root():
    return {"status": "healthy", "service": "CareSmart AI Backend"}