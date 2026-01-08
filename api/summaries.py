from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db.session import get_db
from models.summary import Summary
from schemas.summary import (
    SummaryCreate,
    SummaryUpdate,
    SummaryResponse,
)
from services.llm_client import summarize_text

router = APIRouter()

# POST (External API used here)
@router.post("/", response_model=SummaryResponse, status_code=status.HTTP_201_CREATED)
async def create_summary(payload: SummaryCreate, db: Session = Depends(get_db)):
    summary_text = await summarize_text(payload.text)

    summary = Summary(
        original_text=payload.text,
        summary=summary_text,
    )

    db.add(summary)
    db.commit()
    db.refresh(summary)
    return summary

# GET
@router.get("/{summary_id}", response_model=SummaryResponse)
def get_summary(summary_id: int, db: Session = Depends(get_db)):
    summary = db.query(Summary).get(summary_id)
    if not summary:
        raise HTTPException(status_code=404, detail="Summary not found")
    return summary

# PUT
@router.put("/{summary_id}", response_model=SummaryResponse)
def update_summary(
    summary_id: int,
    payload: SummaryUpdate,
    db: Session = Depends(get_db),
):
    summary = db.query(Summary).get(summary_id)
    if not summary:
        raise HTTPException(status_code=404, detail="Summary not found")

    summary.summary = payload.summary
    db.commit()
    db.refresh(summary)
    return summary

# DELETE
@router.delete("/{summary_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_summary(summary_id: int, db: Session = Depends(get_db)):
    summary = db.query(Summary).get(summary_id)
    if not summary:
        raise HTTPException(status_code=404, detail="Summary not found")

    db.delete(summary)
    db.commit()
