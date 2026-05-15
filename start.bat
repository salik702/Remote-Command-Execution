@echo off
cd /d "%~dp0backend"
if not exist venv\Scripts\python.exe (
  echo Creating virtual environment...
  python -m venv venv
  call venv\Scripts\activate.bat
  pip install -r requirements.txt
) else (
  call venv\Scripts\activate.bat
)

python app.py
pause
