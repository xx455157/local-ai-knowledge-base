# 本地 AI 知識庫 - 簡化版 PowerShell 安裝腳本
# 專注於核心功能，避免複雜的錯誤處理

param(
    [switch]$Quiet
)

Write-Host "========================================" -ForegroundColor Magenta
Write-Host "本地 AI 知識庫 - 簡化版安裝" -ForegroundColor Magenta
Write-Host "========================================" -ForegroundColor Magenta
Write-Host ""

# 檢查是否在正確目錄
if (-not (Test-Path "main.py")) {
    Write-Host "❌ 錯誤: 未找到 main.py 檔案" -ForegroundColor Red
    Write-Host "請確認您在正確的專案目錄中執行此腳本" -ForegroundColor Yellow
    if (-not $Quiet) { 
        Read-Host "按 Enter 鍵退出" 
    }
    exit 1
}

Write-Host "✅ 找到主程式檔案" -ForegroundColor Green

# 檢查 Python
Write-Host ""
Write-Host "檢查 Python 環境..." -ForegroundColor Cyan

$pythonFound = $false
try {
    $result = & python --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Python 已安裝: $result" -ForegroundColor Green
        $pythonFound = $true
    }
} catch {
    # Python 不可用
}

if (-not $pythonFound) {
    Write-Host "❌ 未找到 Python" -ForegroundColor Red
    Write-Host ""
    Write-Host "請先安裝 Python:" -ForegroundColor Yellow
    Write-Host "1. 前往 https://www.python.org/downloads/" -ForegroundColor White
    Write-Host "2. 下載並安裝 Python 3.8 或更高版本" -ForegroundColor White
    Write-Host "3. 安裝時請勾選 'Add Python to PATH'" -ForegroundColor White
    Write-Host ""
    if (-not $Quiet) { 
        Read-Host "按 Enter 鍵退出" 
    }
    exit 1
}

# 安裝 Python 套件
Write-Host ""
Write-Host "安裝 Python 套件..." -ForegroundColor Cyan

$packages = @(
    "pyyaml",
    "loguru", 
    "watchdog",
    "pydantic",
    "fastapi",
    "uvicorn",
    "gradio",
    "requests"
)

Write-Host "升級 pip..." -ForegroundColor White
try {
    & python -m pip install --upgrade pip --quiet
    Write-Host "✅ pip 升級完成" -ForegroundColor Green
} catch {
    Write-Host "⚠️ pip 升級可能有問題，繼續安裝套件..." -ForegroundColor Yellow
}

foreach ($package in $packages) {
    Write-Host "安裝 $package..." -ForegroundColor White -NoNewline
    try {
        & python -m pip install $package --quiet
        Write-Host " ✅" -ForegroundColor Green
    } catch {
        Write-Host " ⚠️" -ForegroundColor Yellow
    }
}

# 建立目錄
Write-Host ""
Write-Host "建立必要目錄..." -ForegroundColor Cyan

$directories = @("data", "data\documents", "data\vector_db", "logs")

foreach ($dir in $directories) {
    if (-not (Test-Path $dir)) {
        try {
            New-Item -ItemType Directory -Path $dir -Force | Out-Null
            Write-Host "✅ 建立目錄: $dir" -ForegroundColor Green
        } catch {
            Write-Host "⚠️ 建立目錄失敗: $dir" -ForegroundColor Yellow
        }
    } else {
        Write-Host "✅ 目錄已存在: $dir" -ForegroundColor Green
    }
}

# 建立範例文件
Write-Host ""
Write-Host "建立範例文件..." -ForegroundColor Cyan

$sampleFile = "data\documents\範例文件.txt"
if (-not (Test-Path $sampleFile)) {
    $sampleContent = @"
這是一個測試文件。

本文件包含一些範例內容，用於測試知識庫的功能。

知識庫可以處理中文內容，並支援文件檢索和問答功能。

您可以將更多文件放入 data\documents 資料夾中。

支援的檔案格式：
- TXT: 純文字檔案
- PDF: PDF 文件
- DOCX: Word 文件
- CSV: 逗號分隔值檔案
"@
    
    try {
        $sampleContent | Out-File -FilePath $sampleFile -Encoding UTF8
        Write-Host "✅ 建立範例文件: $sampleFile" -ForegroundColor Green
    } catch {
        Write-Host "⚠️ 建立範例文件失敗" -ForegroundColor Yellow
    }
} else {
    Write-Host "✅ 範例文件已存在" -ForegroundColor Green
}

# 測試安裝
Write-Host ""
Write-Host "測試安裝..." -ForegroundColor Cyan

try {
    $testResult = & python -c "import yaml, loguru, watchdog, pydantic, fastapi, gradio; print('所有套件驗證成功')" 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ $testResult" -ForegroundColor Green
    } else {
        Write-Host "⚠️ 某些套件可能未正確安裝" -ForegroundColor Yellow
    }
} catch {
    Write-Host "⚠️ 套件驗證失敗，但系統仍可能正常運作" -ForegroundColor Yellow
}

# 完成訊息
Write-Host ""
Write-Host "========================================" -ForegroundColor Magenta
Write-Host "🎉 安裝完成！" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Magenta
Write-Host ""

Write-Host "🚀 啟動方式：" -ForegroundColor Cyan
Write-Host "1. 執行: .\Start-Simple.ps1" -ForegroundColor White
Write-Host "2. 或執行: python run_simple.py" -ForegroundColor White
Write-Host "3. 或執行: python main.py" -ForegroundColor White
Write-Host ""

Write-Host "🌐 啟動後訪問：http://localhost:7860" -ForegroundColor Yellow
Write-Host ""

Write-Host "📁 使用說明：" -ForegroundColor Cyan
Write-Host "- 將文件放入 data\documents 資料夾" -ForegroundColor White
Write-Host "- 系統會自動處理並建立索引" -ForegroundColor White
Write-Host "- 在網頁介面中與 AI 對話" -ForegroundColor White
Write-Host ""

if (-not $Quiet) {
    Read-Host "按 Enter 鍵退出"
}

