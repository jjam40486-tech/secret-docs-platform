from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from .database import get_db

app = FastAPI(title="Secret Docs Platform API")


@app.get("/api/ping")
def ping():
    """DB 없이 서버만 살아있는지 확인 (CI 테스트용)."""
    return {"message": "pong"}


@app.get("/api/health")
def health(db: Session = Depends(get_db)):
    """프론트 → nginx → 백엔드 → DB 까지 전부 연결되는지 확인."""
    db.execute(text("SELECT 1"))
    return {"status": "ok", "db": "connected"}

# 여기에 앞으로 라우터를 추가:
#   auth(로그인), documents(문서 CRUD), admin(권한부여), soc(관제) ...
