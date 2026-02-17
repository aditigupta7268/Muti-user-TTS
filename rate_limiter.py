import time
from fastapi import HTTPException
from datetime import datetime
from sqlalchemy.orm import Session
from models import UsageLog
from fastapi import HTTPException

request_store = {}


def check_rate_limit(user_id: int, rate_limit: int):
    current_time = time.time()
    window = 60  # 60 seconds

    if user_id not in request_store:
        request_store[user_id] = []

    # remove old timestamps
    request_store[user_id] = [
        t for t in request_store[user_id]
        if current_time - t < window
    ]

    if len(request_store[user_id]) >= rate_limit:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    request_store[user_id].append(current_time)

def check_monthly_limit(user, db: Session, text_length: int):

    now = datetime.utcnow()

    first_day = datetime(now.year, now.month, 1)

    total_usage = db.query(UsageLog).filter(
        UsageLog.user_id == user.id,
        UsageLog.timestamp >= first_day
    ).all()

    total_chars = sum(u.text_length for u in total_usage)

    if total_chars + text_length > user.monthly_limit:
        raise HTTPException(status_code=403, detail="Monthly limit exceeded")
