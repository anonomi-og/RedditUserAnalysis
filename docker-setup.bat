@echo off
REM Reddit User Analysis - Docker Setup Script for Windows

echo.
echo ================================
echo Reddit User Analysis - Docker Setup
echo ================================
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker is not installed. Please install Docker Desktop first.
    echo Visit: https://docs.docker.com/desktop/install/windows-install/
    pause
    exit /b 1
)

REM Check if Docker Compose is installed
docker-compose --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker Compose is not installed. Please install Docker Desktop first.
    pause
    exit /b 1
)

echo [OK] Docker and Docker Compose are installed
echo.

REM Check if .env file exists
if not exist .env (
    echo [WARNING] No .env file found. Creating from template...
    copy .env.docker .env
    echo [OK] Created .env file
    echo.
    echo [IMPORTANT] Please edit the .env file and add your API credentials:
    echo    - REDDIT_CLIENT_ID
    echo    - REDDIT_CLIENT_SECRET
    echo    - OPENAI_API_KEY
    echo.
    pause
) else (
    echo [OK] .env file exists
)

echo.
echo Building and starting containers...
docker-compose up -d --build

echo.
echo Waiting for services to be ready...
timeout /t 5 /nobreak >nul

echo.
echo [OK] Containers are running!
echo.
echo Access the application:
echo    Frontend: http://localhost
echo    Backend API: http://localhost:8000
echo    API Docs: http://localhost:8000/docs
echo.
echo View logs:
echo    docker-compose logs -f
echo.
echo Stop the application:
echo    docker-compose down
echo.
pause
