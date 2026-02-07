@echo off
echo ==========================================
echo      Resume Screener Pro - Launcher
echo ==========================================
echo.

:: 1. Ensure we are in the correct folder
cd /d "%~dp0"

:: 2. Check if requirements.txt exists. If not, create it automatically.
if not exist requirements.txt (
    echo [INFO] requirements.txt not found. Creating it now...
    echo streamlit > requirements.txt
    echo pandas >> requirements.txt
    echo scikit-learn >> requirements.txt
    echo PyPDF2 >> requirements.txt
    echo python-docx >> requirements.txt
    echo matplotlib >> requirements.txt
    echo nltk >> requirements.txt
    echo [INFO] File created successfully.
)

:: 3. Install dependencies
echo [1/2] Checking/Installing dependencies...
python -m pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Installation failed. Please check your internet connection.
    pause
    exit /b %errorlevel%
)

:: 4. Run the App
echo.
echo [2/2] Launching Application...
python -m streamlit run main.py

pause