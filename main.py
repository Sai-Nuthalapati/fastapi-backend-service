from fastapi import FastAPI
from api.summaries import router
from db.base import Base
from db.session import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="LLM Text Summarization API")

app.include_router(router, prefix="/summaries", tags=["Summaries"])
