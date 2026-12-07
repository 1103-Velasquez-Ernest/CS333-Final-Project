@echo off
cd /d "%~dp0"

echo ======================================
echo     Video Game Sales Application
echo ======================================
echo.

echo Starting PostgreSQL...
docker compose up -d db

if errorlevel 1 goto error

echo.
echo Building and launching application...
docker compose run --build --rm app

if errorlevel 1 goto error

echo.
echo Application closed.
pause
exit /b 0

:error
echo.
echo Something went wrong. Check the messages above.
pause
exit /b 1