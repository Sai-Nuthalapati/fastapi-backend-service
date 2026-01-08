from pydantic import BaseModel, Field

class SummaryCreate(BaseModel):
    text: str = Field(..., min_length=10)

class SummaryUpdate(BaseModel):
    summary: str = Field(..., min_length=5)

class SummaryResponse(BaseModel):
    # id: int
    original_text: str
    summary: str

    model_config = {
        "from_attributes": True
    }
