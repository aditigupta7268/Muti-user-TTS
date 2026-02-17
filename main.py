from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from models import User, UsageLog
from auth import get_current_user
from rate_limiter import check_rate_limit, check_monthly_limit
from tts_service import generate_tts
import admin

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(admin.router)


@app.post("/tts")
def text_to_speech(
    text: str,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    # Rate Limit Check
    check_rate_limit(user.id, user.rate_limit)

    text_length = len(text)

    # Monthly Limit Check
    check_monthly_limit(user, db, text_length)

    # Generate Audio
    filename, file_size = generate_tts(text)

    # Log Usage
    usage = UsageLog(
        user_id=user.id,
        text_length=text_length,
        file_size=file_size
    )

    db.add(usage)
    db.commit()

    return {
        "message": "TTS Generated",
        "file": filename,
        "size": file_size
    }
