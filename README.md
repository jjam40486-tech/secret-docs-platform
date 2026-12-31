# 비밀문서 열람·관제 플랫폼 (프로젝트 뼈대)

겉은 보안 지식 검색 사이트, 속은 등급별 기밀 문서를 다루는 3계층 웹 플랫폼의 **시작 뼈대**입니다.
`docker compose up -d` 한 줄로 프론트·백엔드·DB·nginx가 모두 뜨고, 전 계층 연결이 확인됩니다.

## 구성
```
secret-docs-platform/
├─ docker-compose.yml      # 4개 컨테이너 정의
├─ .env.example            # 환경변수 예시 (복사해서 .env 생성)
├─ nginx/nginx.conf        # 리버스 프록시 + 방화벽(IP차단·속도제한)
├─ backend/                # FastAPI + Uvicorn
│  ├─ app/main.py          # API 진입점 (/api/ping, /api/health)
│  ├─ app/database.py      # PostgreSQL 연결
│  └─ tests/test_health.py # CI용 테스트
├─ frontend/               # React (Vite)
│  └─ src/App.jsx          # 전 계층 연결 상태 표시
└─ .github/workflows/ci.yml# 빌드 → 테스트 → 이미지 푸시
```

컨테이너 4개: **nginx(입구, 80) → frontend(3000) / backend(8000) → db(5432)**.
frontend·backend는 호스트에 직접 포트를 열지 않고 **nginx 뒤에만** 노출됩니다.

## 실행 방법
사전 준비: **Docker Desktop**(Windows는 WSL2 필요).

```bash
# 1) 환경변수 파일 생성
cp .env.example .env        # Windows PowerShell:  copy .env.example .env
#    .env 를 열어 비밀번호·키를 원하는 값으로 수정

# 2) 전체 실행
docker compose up -d --build

# 3) 접속
#    http://localhost         → "백엔드 연결됨 (status: ok, DB: connected)" 이 보이면 성공

# 종료
docker compose down          # 데이터까지 지우려면:  docker compose down -v
```

### 접속 주소
| 대상 | 주소 |
|---|---|
| 사이트 전체 | http://localhost (또는 http://호스트IP) |
| API | http://localhost/api/ping , http://localhost/api/health |

## 칼리에서 공격할 때 (방법 B)
- 윈도우 방화벽에서 **80번 인바운드 허용**(Docker Desktop이 보통 자동 처리).
- 칼리에서 대상은 **윈도우의 호스트전용 IP**(예 `192.168.56.1`), `127.0.0.1` 아님.
- 연결 확인 순서: `ping 윈도우IP` → 브라우저로 `http://윈도우IP` → 그 다음 공격.

## 방화벽(nginx)
- `nginx/nginx.conf`의 `deny <IP>;` 줄로 IP 차단. 수정 후 반영:
  ```bash
  docker compose exec nginx nginx -s reload
  ```
- 속도 제한은 `/api/`에 적용(초당 10, 순간 20까지). 로그인 등에 맞춰 조절하세요.
- **주의:** 공격자 IP를 로그에 제대로 남기려면 백엔드에서 `X-Forwarded-For` 헤더를 읽어야 합니다(그냥 접속 IP를 쓰면 전부 nginx IP로 찍힘).

## CI (GitHub Actions)
- `main`/`develop` push, PR마다: **의존성 설치 → pytest → 도커 이미지 빌드 → GHCR 푸시**.
- GHCR 사용을 위해 저장소 설정에서 Actions의 package 쓰기 권한이 필요할 수 있습니다.

## 다음 할 일 (여기부터 채움)
- [ ] DB 테이블: `users`, `documents`, `access_logs`, `alerts`, `blocked_ips`
- [ ] 로그인(JWT) + 등급(0~3)·역할(USER/ADMIN/SUPERADMIN) 검증
- [ ] 문서 CRUD + 등급별 열람 통제
- [ ] 감사 로그 + SOC 대시보드
- [ ] 시연용 초기 데이터 자동 입력
- [ ] E2E 테스트(Playwright), 침투 테스트 시나리오

## 유의할 점
- `.env` 는 **절대 커밋 금지**(`.gitignore`에 포함됨). 공유는 `.env.example`로.
- `AES_KEY`는 **정확히 32바이트**. 개발 중 바꾸면 기존 암호화 데이터를 못 읽습니다.
- 최종 제출 시 `docker-compose.yml`의 개발용 `volumes`/`--reload`는 빼도 됩니다.
- 채점은 **새 PC에서** 받아 실행하니, 제출 전 깨끗한 환경에서 `docker compose up -d`를 꼭 확인하세요.
