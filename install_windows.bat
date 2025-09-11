@echo off
:: 設定 UTF-8 編碼
chcp 65001 >nul 2>&1
setlocal enabledelayedexpansion

echo ========================================
echo 本地 AI 知識庫與推理環境 - Windows 安裝
echo ========================================
echo.

:: 檢查 Python 是否已安裝
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [錯誤] 未找到 Python，請先安裝 Python 3.8 或更高版本
    echo 下載地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [資訊] 檢測到 Python 版本:
python --version

:: 檢查 pip 是否可用
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [錯誤] pip 不可用，請檢查 Python 安裝
    pause
    exit /b 1
)

echo [資訊] 開始安裝 Python 依賴套件...
echo.

:: 升級 pip
echo [步驟 1/4] 升級 pip...
python -m pip install --upgrade pip

:: 安裝基本依賴
echo [步驟 2/4] 安裝基本依賴套件...
pip install pyyaml loguru watchdog pydantic fastapi uvicorn gradio requests

:: 建立必要目錄
echo [步驟 3/4] 建立必要目錄...
if not exist "data\documents" mkdir data\documents
if not exist "data\vector_db" mkdir data\vector_db
if not exist "logs" mkdir logs

:: 建立範例文件
echo [步驟 4/4] 建立範例文件...
echo 這是一個測試文件。> data\documents\範例文件.txt
echo.>> data\documents\範例文件.txt
echo 本文件包含一些範例內容，用於測試知識庫的功能。>> data\documents\範例文件.txt
echo.>> data\documents\範例文件.txt
echo 知識庫可以處理中文內容，並支援文件檢索和問答功能。>> data\documents\範例文件.txt
echo.>> data\documents\範例文件.txt
echo 您可以將更多文件放入 data\documents 資料夾中。>> data\documents\範例文件.txt

echo.
echo ========================================
echo 安裝完成！
echo ========================================
echo.
echo 使用方法:
echo 1. 執行 start_windows.bat 啟動系統
echo 2. 開啟瀏覽器訪問 http://localhost:7860
echo 3. 將文件放入 data\documents 資料夾
echo 4. 在網頁介面中與 AI 對話
echo.
echo 支援的檔案格式: txt, pdf, docx, csv
echo.
pause

