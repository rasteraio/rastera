from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routes import projects, datasets, analysis

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Rastera Backend")

# CORS (allow all for now; lock down later)
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(projects.router)
app.include_router(datasets.router)
app.include_router(analysis.router)


@app.get("/health")
def health():
    return {"status": "ok"}

