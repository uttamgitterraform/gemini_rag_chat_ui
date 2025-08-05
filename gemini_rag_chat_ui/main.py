from fastapi import FastAPI, Request
from llama_index import VectorStoreIndex, SimpleDirectoryReader, ServiceContext
from llama_index.embeddings import GeminiEmbedding
from llama_index.llms import Gemini
import os

app = FastAPI()

documents = SimpleDirectoryReader("docs").load_data()
embed_model = GeminiEmbedding(model_name="models/embedding-001", api_key=os.getenv("GEMINI_API_KEY"))
llm = Gemini(api_key=os.getenv("GEMINI_API_KEY"))
service_context = ServiceContext.from_defaults(embed_model=embed_model, llm=llm)
index = VectorStoreIndex.from_documents(documents, service_context=service_context)
query_engine = index.as_query_engine()

@app.get("/ask")
async def ask(question: str):
    response = query_engine.query(question)
    return {"answer": str(response)}