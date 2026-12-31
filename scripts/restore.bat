@echo off
setlocal
cd /d "%~dp0.."
set DB_USER=sdp_user
set DB_NAME=secretdocs

if "%~1"=="" (
  echo Usage: scripts\restore.bat backups\backup_FILENAME.sql
  echo.
  echo === available backups ===
  if exist backups dir /b backups\*.sql
  exit /b 1
)

echo [RESTORE] %~1
docker compose exec -T db psql -U %DB_USER% -d %DB_NAME% < "%~1"
if %errorlevel%==0 (echo [OK] restored) else (echo [FAIL] check file path and Docker)
endlocal
