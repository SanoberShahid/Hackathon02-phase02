@echo off
REM Startup script for the Todo API backend on Windows

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
pip install -r requirements.txt

REM Run the application
uvicorn main:app --host 0.0.0.0 --port 8000 --reload