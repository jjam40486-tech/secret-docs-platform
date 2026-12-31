@echo off
setlocal
cd /d "%~dp0.."
REM === DB backup script ===
REM If you changed .env, update these two lines to match it
set DB_USER=sdp_user
set DB_NAME=secretdocs

for /f %%i in ('powershell -NoProfile -Command "Get-Date -Format yyyyMMdd_HHmmss"') do set TS=%%i
if not exist backups mkdir backups

echo [BACKUP] start %TS%
docker compose exec -T db pg_dump -U %DB_USER% -d %DB_NAME% --clean --if-exists > backups\backup_%TS%.sql
if %errorlevel%==0 (echo [OK] backups\backup_%TS%.sql) else (echo [FAIL] check Docker is running and DB user/name)
endlocal
