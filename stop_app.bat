@echo off
cd /d "%~dp0"

echo Stopping application and database...
docker compose down

echo.
echo Application services stopped.
pause