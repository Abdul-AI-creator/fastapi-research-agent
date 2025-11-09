from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import agent, export

app = FastAPI(title="FastAPI Research Agent (Exact Spec)", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(agent.router, prefix="/agent", tags=["Research Agent"])
app.include_router(export.router, prefix="/export", tags=["Export"])

@app.get("/health")
async def health():
    return {"status": "ok"}
