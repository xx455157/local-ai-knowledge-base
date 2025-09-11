@echo off
:: 設定 UTF-8 編碼
chcp 65001 >nul 2>&1
setlocal enabledelayedexpansion

:: 設定環境變數
set PYTHONIOENCODING=utf-8
set PYTHONUTF8=1

echo 🤖 本地 AI 知識庫與推理環境
echo ========================================

:: 檢查是否在正確目錄
if not exist "main.py" (
    if not exist "run_simple.py" (
        echo ❌ 錯誤: 未找到主程式檔案
        echo 請確認您在正確的專案目錄中
        echo.
        pause
        exit /b 1
    )
)

:: 檢查 Python
python --version >nul 2>&1
if !errorlevel! neq 0 (
    echo ❌ 錯誤: 未找到 Python
    echo 請先安裝 Python 3.8+ 或執行 setup_windows.bat
    echo.
    pause
    exit /b 1
)

echo ✅ Python 環境正常
python --version

:: 選擇執行方式
echo.
echo 🚀 啟動系統...
echo 💡 按 Ctrl+C 可停止系統
echo 🌐 Web 介面: http://localhost:7860
echo ========================================
echo.

:: 優先使用 run_simple.py
if exist "run_simple.py" (
    python run_simple.py
) else (
    python main.py
)

echo.
echo 👋 系統已停止
pause

