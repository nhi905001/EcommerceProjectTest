#!/bin/bash

echo "========================================"
echo " Saucedemo Test Automation"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo ""

# Install/Update dependencies
echo "Installing dependencies..."
pip install -r requirements.txt
echo ""

# Create reports directory if it doesn't exist
mkdir -p reports

# Run tests
echo "========================================"
echo " Running Tests"
echo "========================================"
echo ""
pytest -v --html=reports/report.html --self-contained-html

echo ""
echo "========================================"
echo " Test Execution Complete"
echo "========================================"
echo ""
echo "Report generated at: reports/report.html"
echo ""

