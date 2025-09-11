@echo off
:: 設定 UTF-8 編碼
chcp 65001 >nul 2>&1
setlocal enabledelayedexpansion

echo ========================================
echo 本地 AI 知識庫與推理環境 - 啟動中
echo ========================================
echo.

:: 檢查 Python 是否可用
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [錯誤] 未找到 Python，請先執行 install_windows.bat 安裝
    pause
    exit /b 1
)

:: 檢查主程式是否存在
if not exist "main.py" (
    echo [錯誤] 未找到 main.py，請確認在正確的目錄中
    pause
    exit /b 1
)

echo [資訊] 正在啟動本地 AI 知識庫系統...
echo [資訊] Web 介面將在 http://localhost:7860 啟動
echo [資訊] 按 Ctrl+C 可停止系統
echo.

:: 啟動主程式
python main.py

echo.
echo [資訊] 系統已停止
pause

