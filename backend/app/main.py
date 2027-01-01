from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict, Field

from .database import get_db

app = FastAPI(title="Secret Docs Platform API")

# admin_note는 지금은 응답 필터링 확인 용도
# summary는 문서 미리보기 용도

# 실습용 가상 문서. 실제 발행 자료가 아님.
PUBLIC_DOCUMENTS = [
    {"id": 1, "title": "KISA 웹 보안 가이드", "agency": "KISA", "admin_note": "관리자_메모"},
    {"id": 2, "title": "OWASP 웹 보안 점검표", "agency": "OWASP"},
    {"id": 3, "title": "KISA 개인정보 보호 가이드", "agency": "KISA"},
]


class PublicDocumentCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    title: str = Field(min_length=1, max_length=100)
    agency: str = Field(min_length=1, max_length=50)
    summary: str | None = Field(default=None, max_length=500)


class PublicDocumentUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    title: str | None = Field(default=None, min_length=1, max_length=100)
    agency: str | None = Field(default=None, min_length=1, max_length=50)
    summary: str | None = Field(default=None, max_length=500)


class PublicDocumentRead(BaseModel):
    id: int
    title: str
    agency: str
    summary: str | None = None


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

# 중복으로 사용되는 함수
def find_public_document(document_id: int) -> dict:
    for doc in PUBLIC_DOCUMENTS:
        if doc["id"] == document_id:
            return doc

    raise HTTPException(status_code=404, detail="공개 문서를 찾을 수 없습니다.")


@app.get("/api/public-documents", response_model=list[PublicDocumentRead])
def list_public_documents(agency: str | None = None):
    if agency is None:
        return PUBLIC_DOCUMENTS
    return [doc for doc in PUBLIC_DOCUMENTS if doc["agency"] == agency]


@app.get("/api/public-documents/{document_id}", response_model=PublicDocumentRead)
def get_public_document(document_id: int):
    return find_public_document(document_id)


@app.post("/api/public-documents", response_model=PublicDocumentRead, status_code=status.HTTP_201_CREATED,)
def create_public_document(document_in: PublicDocumentCreate):
    new_id = max((doc["id"] for doc in PUBLIC_DOCUMENTS), default=0) + 1
    document = {"id": new_id, **document_in.model_dump(), "admin_note": ""}
    PUBLIC_DOCUMENTS.append(document)
    return document


@app.put("/api/public-documents/{document_id}", response_model=PublicDocumentRead)
def replace_public_document(document_id: int, document_in: PublicDocumentCreate):
    document = find_public_document(document_id)
    document.update(document_in.model_dump())
    return document


@app.patch("/api/public-documents/{document_id}", response_model=PublicDocumentRead)
def update_public_document(document_id: int, document_in: PublicDocumentUpdate):
    document = find_public_document(document_id)
    changes = document_in.model_dump(exclude_unset=True, exclude_none=True)
    document.update(changes)
    return document


@app.delete("/api/public-documents/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_public_document(document_id: int):
    document = find_public_document(document_id)
    PUBLIC_DOCUMENTS.remove(document)
