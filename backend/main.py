from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"Ping": "Pong"}

@app.post("/pipelines/parse")
def parse_pipeline(payload: dict):
    nodes = payload.get("nodes", [])
    edges = payload.get("edges", [])

    
    return {
        "num_nodes": len(nodes),
        "num_edges": len(edges),
        "is_dag": True,
    }
