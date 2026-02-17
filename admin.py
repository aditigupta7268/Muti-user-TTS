from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import UsageLog, User
from sqlalchemy import func

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/usage/{user_id}")
def get_user_usage(user_id: int, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        return {"error": "User not found"}

    total_chars = db.query(func.sum(UsageLog.text_length)).filter(
        UsageLog.user_id == user_id
    ).scalar()

    total_files = db.query(func.count(UsageLog.id)).filter(
        UsageLog.user_id == user_id
    ).scalar()

    return {
        "user": user.username,
        "total_characters_used": total_chars or 0,
        "total_requests": total_files
    }
