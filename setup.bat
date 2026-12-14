@echo off
setlocal

:: Create virtual environment
if not exist ".venv\" (
    echo Creating virtual environment...
    py -m venv .venv
)

echo Activating virtual environment...
call .venv\Scripts\activate.bat

:: Install or update requirements
echo Installing requirements...
python -m pip install -r requirements.txt

echo Done! Virtual environment is ready.
pause
