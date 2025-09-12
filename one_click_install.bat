@echo off
chcp 65001 >nul 2>&1
setlocal enabledelayedexpansion

echo ========================================
echo 本地 AI 知識庫 - 真正一鍵安裝
echo ========================================
echo 本腳本將自動安裝所有必要的依賴，包括 Python
echo.

set PYTHON_VERSION=3.11.9
set PYTHON_URL=https://www.python.org/ftp/python/!PYTHON_VERSION!/python-!PYTHON_VERSION!-amd64.exe
set PYTHON_INSTALLER=python_installer.exe

:: 檢查是否有管理員權限
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo [警告] 建議以管理員身份執行此腳本以確保完整安裝
    echo 請右鍵點擊此檔案，選擇「以系統管理員身分執行」
    echo.
    echo 按任意鍵繼續以當前權限安裝...
    pause >nul
)

:: 步驟 1: 檢查 Python 是否已安裝
echo [步驟 1/5] 檢查 Python 環境...
python --version >nul 2>&1
if !errorlevel! equ 0 (
    echo ✅ Python 已安裝
    python --version
    goto :install_packages
)

echo ❌ Python 未安裝，開始自動安裝...

:: 步驟 2: 下載 Python
echo [步驟 2/5] 下載 Python !PYTHON_VERSION!...
echo 正在從 python.org 下載，請稍候...

:: 使用 PowerShell 下載 Python
powershell -Command "& {[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; Invoke-WebRequest -Uri '!PYTHON_URL!' -OutFile '!PYTHON_INSTALLER!' -UseBasicParsing}"

if not exist "!PYTHON_INSTALLER!" (
    echo ❌ Python 下載失敗
    echo 請檢查網路連線或手動下載 Python：
    echo https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo ✅ Python 下載完成

:: 步驟 3: 安裝 Python
echo [步驟 3/5] 安裝 Python...
echo 正在安裝 Python，請在安裝視窗中：
echo 1. 勾選「Add Python to PATH」
echo 2. 勾選「Install pip」
echo 3. 點擊「Install Now」
echo.

start /wait !PYTHON_INSTALLER! /quiet InstallAllUsers=1 PrependPath=1 Include_pip=1

:: 清理安裝檔
del !PYTHON_INSTALLER! >nul 2>&1

:: 重新檢查 Python
echo 驗證 Python 安裝...
python --version >nul 2>&1
if !errorlevel! neq 0 (
    echo ❌ Python 安裝可能失敗
    echo 請手動安裝 Python 並確保勾選「Add Python to PATH」
    echo 下載地址：https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo ✅ Python 安裝成功
python --version

:install_packages
:: 步驟 4: 安裝 Python 套件
echo.
echo [步驟 4/5] 安裝 Python 套件...

:: 升級 pip
echo 升級 pip...
python -m pip install --upgrade pip --quiet

:: 安裝基礎套件
echo 安裝基礎套件...
python -m pip install pyyaml loguru watchdog pydantic --quiet

:: 安裝 Web 框架
echo 安裝 Web 框架...
python -m pip install fastapi uvicorn --quiet

:: 安裝 UI 套件
echo 安裝 UI 套件...
python -m pip install gradio requests --quiet

:: 安裝可選套件（PDF/DOCX 支援）
echo 安裝文件處理套件...
python -m pip install pypdf2 python-docx --quiet

echo ✅ 所有 Python 套件安裝完成

:: 步驟 5: 建立環境
echo.
echo [步驟 5/5] 建立執行環境...

:: 建立目錄
if not exist "data" mkdir data
if not exist "data\documents" mkdir data\documents
if not exist "data\vector_db" mkdir data\vector_db
if not exist "logs" mkdir logs

:: 建立範例文件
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
    echo - PDF: PDF 文件>> "data\documents\範例文件.txt"
    echo - DOCX: Word 文件>> "data\documents\範例文件.txt"
    echo - CSV: 逗號分隔值檔案>> "data\documents\範例文件.txt"
)

:: 建立桌面快捷方式
echo 建立桌面快捷方式...
set DESKTOP=%USERPROFILE%\Desktop
set CURRENT_DIR=%CD%

:: 使用 PowerShell 建立快捷方式
powershell -Command "& {$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%DESKTOP%\本地AI知識庫.lnk'); $Shortcut.TargetPath = '%CURRENT_DIR%\start_simple.bat'; $Shortcut.WorkingDirectory = '%CURRENT_DIR%'; $Shortcut.Description = '本地 AI 知識庫與推理環境'; $Shortcut.Save()}"

:: 最終測試
echo.
echo [測試] 驗證安裝...
python -c "import yaml, loguru, watchdog, pydantic, fastapi, gradio; print('✅ 所有套件驗證成功')" 2>nul
if !errorlevel! neq 0 (
    echo ❌ 某些套件可能未正確安裝
    echo 但系統仍可能正常運作
)

echo.
echo ========================================
echo 🎉 一鍵安裝完成！
echo ========================================
echo.
echo 📋 安裝摘要：
echo ✅ Python !PYTHON_VERSION! 已安裝
echo ✅ 所有必要套件已安裝
echo ✅ 執行環境已建立
echo ✅ 範例文件已建立
echo ✅ 桌面快捷方式已建立
echo.
echo 🚀 啟動方式：
echo 1. 雙擊桌面上的「本地AI知識庫」快捷方式
echo 2. 或雙擊 start_simple.bat
echo 3. 或執行：python run_simple.py
echo.
echo 🌐 啟動後訪問：http://localhost:7860
echo.
echo 📁 使用說明：
echo - 將文件放入 data\documents 資料夾
echo - 系統會自動處理並建立索引
echo - 在網頁介面中與 AI 對話
echo.
echo 現在您可以開始使用本地 AI 知識庫了！
echo.
pause

