@echo off
:: 設定 UTF-8 編碼
chcp 65001 >nul 2>&1
setlocal enabledelayedexpansion

echo ========================================
echo 本地 AI 知識庫與推理環境 - 完整安裝
echo ========================================
echo.

:: 設定環境變數
set PYTHONIOENCODING=utf-8
set PYTHONUTF8=1

:: 檢查是否在正確的目錄
if not exist "main.py" (
    echo [錯誤] 請確認您在正確的專案目錄中執行此腳本
    echo 目錄中應包含 main.py 檔案
    echo.
    pause
    exit /b 1
)

:: 檢查 Python 是否已安裝
echo [步驟 1/6] 檢查 Python 環境...
python --version >nul 2>&1
if !errorlevel! neq 0 (
    echo [錯誤] 未找到 Python，請先安裝 Python 3.8 或更高版本
    echo 下載地址: https://www.python.org/downloads/
    echo.
    echo 安裝 Python 時請勾選：
    echo - Add Python to PATH
    echo - Install pip
    echo.
    pause
    exit /b 1
)

echo [資訊] 檢測到 Python 版本:
python --version

:: 檢查 pip 是否可用
echo.
echo [步驟 2/6] 檢查 pip 工具...
pip --version >nul 2>&1
if !errorlevel! neq 0 (
    echo [錯誤] pip 不可用，請檢查 Python 安裝
    echo 請重新安裝 Python 並確保勾選 "Install pip"
    echo.
    pause
    exit /b 1
)

:: 升級 pip
echo.
echo [步驟 3/6] 升級 pip...
python -m pip install --upgrade pip --quiet

:: 安裝基本依賴
echo.
echo [步驟 4/6] 安裝 Python 依賴套件...
echo 這可能需要幾分鐘時間，請耐心等待...
echo.

:: 分別安裝套件，避免衝突
echo 安裝基礎套件...
pip install pyyaml loguru watchdog pydantic --quiet
if !errorlevel! neq 0 (
    echo [警告] 基礎套件安裝可能有問題，繼續嘗試...
)

echo 安裝 Web 框架...
pip install fastapi uvicorn --quiet
if !errorlevel! neq 0 (
    echo [警告] Web 框架安裝可能有問題，繼續嘗試...
)

echo 安裝 UI 套件...
pip install gradio requests --quiet
if !errorlevel! neq 0 (
    echo [警告] UI 套件安裝可能有問題，繼續嘗試...
)

:: 建立必要目錄
echo.
echo [步驟 5/6] 建立必要目錄...
if not exist "data" mkdir data
if not exist "data\documents" mkdir data\documents
if not exist "data\vector_db" mkdir data\vector_db
if not exist "logs" mkdir logs

echo [資訊] 目錄結構已建立:
echo   - data\documents  (放置您的文件)
echo   - data\vector_db  (向量資料庫)
echo   - logs           (系統日誌)

:: 建立範例文件
echo.
echo [步驟 6/6] 建立範例文件...
if not exist "data\documents\範例文件.txt" (
    echo 這是一個測試文件。> "data\documents\範例文件.txt"
    echo.>> "data\documents\範例文件.txt"
    echo 本文件包含一些範例內容，用於測試知識庫的功能。>> "data\documents\範例文件.txt"
    echo.>> "data\documents\範例文件.txt"
    echo 知識庫可以處理中文內容，並支援文件檢索和問答功能。>> "data\documents\範例文件.txt"
    echo.>> "data\documents\範例文件.txt"
    echo 您可以將更多文件放入 data\documents 資料夾中。>> "data\documents\範例文件.txt"
    echo.>> "data\documents\範例文件.txt"
    echo 支援的檔案格式：>> "data\documents\範例文件.txt"
    echo - TXT: 純文字檔案>> "data\documents\範例文件.txt"
    echo - PDF: PDF 文件 (需要額外安裝 pypdf2)>> "data\documents\範例文件.txt"
    echo - DOCX: Word 文件 (需要額外安裝 python-docx)>> "data\documents\範例文件.txt"
    echo - CSV: 逗號分隔值檔案>> "data\documents\範例文件.txt"
    
    echo [資訊] 已建立範例文件: data\documents\範例文件.txt
)

:: 測試系統
echo.
echo [測試] 驗證安裝...
python -c "import sys; print('Python 路徑:', sys.executable)" 2>nul
python -c "import yaml, loguru, watchdog, pydantic, fastapi, gradio; print('✅ 所有必要套件已安裝')" 2>nul
if !errorlevel! neq 0 (
    echo [警告] 某些套件可能未正確安裝，但系統仍可能正常運作
)

echo.
echo ========================================
echo 安裝完成！
echo ========================================
echo.
echo 🚀 使用方法:
echo 1. 雙擊執行 start_windows.bat 啟動系統
echo 2. 或執行: python main.py
echo 3. 或執行: python run_simple.py
echo.
echo 🌐 系統啟動後訪問: http://localhost:7860
echo.
echo 📁 文件管理:
echo - 將文件放入 data\documents 資料夾
echo - 系統會自動處理並建立索引
echo - 支援格式: txt, pdf, docx, csv
echo.
echo 💡 提示:
echo - 如需完整 PDF 支援: pip install pypdf2
echo - 如需完整 DOCX 支援: pip install python-docx
echo - 如需向量資料庫: pip install chromadb sentence-transformers
echo.
pause

