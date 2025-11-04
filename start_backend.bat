@echo off
REM Start the backend server from the project root (Windows)

REM Check if we're in the right directory
if not exist "backend" (
    echo Error: Please run this script from the project root directory
    exit /b 1
)

REM Activate virtual environment if it exists
if exist "backend\venv\Scripts\activate.bat" (
    call backend\venv\Scripts\activate.bat
)

REM Start the server
uvicorn backend.main:app --reload

