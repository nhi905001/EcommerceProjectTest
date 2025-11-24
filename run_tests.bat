@echo off
echo ========================================
echo  Saucedemo Test Automation
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate
echo.

REM Install/Update dependencies
echo Installing dependencies...
pip install -r requirements.txt
echo.

REM Create reports directory if it doesn't exist
if not exist "reports\" mkdir reports

REM Run tests
echo ========================================
echo  Running Tests
echo ========================================
echo.
pytest -v --html=reports/report.html --self-contained-html

echo.
echo ========================================
echo  Test Execution Complete
echo ========================================
echo.
echo Report generated at: reports\report.html
echo.
pause

