from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/")
def read_root():
    return {"message": "RAG backend is running"}

@app.post("/query")
def query(data: dict):
    user_input = data.get("query", "")
    return {"answer": f"Mock answer for: {user_input}"}