@echo off
cd /d "%~dp0"

echo ======================================
echo   Video Game Sales Deployment
echo ======================================
echo.

echo Loading packaged application...
docker load -i video-game-sales-cli.tar

if errorlevel 1 goto error

echo.
echo Starting PostgreSQL...
docker compose -f docker-compose.deploy.yml up -d db

if errorlevel 1 goto error

echo.
echo Launching application...
docker compose -f docker-compose.deploy.yml run --rm app

echo.
echo Stopping database container...
docker compose -f docker-compose.deploy.yml down

echo.
echo Application closed.
pause
exit /b 0

:error
echo.
echo Something went wrong. Check the messages above.
pause
exit /b 1