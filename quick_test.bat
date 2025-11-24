@echo off
echo ========================================
echo  Quick Test - Saucedemo Automation
echo ========================================
echo.

REM Activate virtual environment
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
) else (
    echo ERROR: Virtual environment not found!
    echo Please run: python -m venv venv
    echo Then run: pip install -r requirements.txt
    pause
    exit /b 1
)

echo Virtual environment activated
echo.

REM Run smoke tests only (faster)
echo Running SMOKE tests (most important tests only)...
echo.
pytest -m smoke -v

echo.
echo ========================================
echo  Quick Test Complete
echo ========================================
echo.
echo To run ALL tests, use: run_tests.bat
echo.
pause

