@echo off
chcp 65001 >nul 2>&1

echo Starting Local AI Knowledge Base...
echo Web interface will be available at: http://localhost:7860
echo Press Ctrl+C to stop
echo.

python run_simple.py

pause

