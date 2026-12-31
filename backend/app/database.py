import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# compose가 넘겨주는 DATABASE_URL 사용. 없으면 로컬 기본값.
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://sdp_user:change_me_please@db:5432/secretdocs",
)

# pool_pre_ping: 끊긴 연결을 미리 걸러 재연결 (DB 재시작 대비)
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

# 앞으로 만들 테이블 모델(users, documents, access_logs ...)이 상속할 베이스
Base = declarative_base()


def get_db():
    """요청마다 DB 세션을 열고 끝나면 닫아주는 의존성."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
