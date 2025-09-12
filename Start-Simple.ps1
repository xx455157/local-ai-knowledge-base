# 本地 AI 知識庫 - 簡化版 PowerShell 啟動腳本

param(
    [switch]$Quiet
)

Write-Host "🤖 本地 AI 知識庫與推理環境" -ForegroundColor Magenta
Write-Host "========================================" -ForegroundColor Magenta
Write-Host ""

# 檢查是否在正確目錄
if (-not (Test-Path "main.py") -and -not (Test-Path "run_simple.py")) {
    Write-Host "❌ 錯誤: 未找到主程式檔案" -ForegroundColor Red
    Write-Host "請確認您在正確的專案目錄中" -ForegroundColor Yellow
    if (-not $Quiet) { 
        Read-Host "按 Enter 鍵退出" 
    }
    exit 1
}

# 檢查 Python
$pythonFound = $false
try {
    $result = & python --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Python 環境正常" -ForegroundColor Green
        Write-Host "ℹ️ $result" -ForegroundColor Cyan
        $pythonFound = $true
    }
} catch {
    # Python 不可用
}

if (-not $pythonFound) {
    Write-Host "❌ 未找到 Python" -ForegroundColor Red
    Write-Host "請先執行 Install-Simple.ps1 安裝 Python 和依賴套件" -ForegroundColor Yellow
    if (-not $Quiet) { 
        Read-Host "按 Enter 鍵退出" 
    }
    exit 1
}

Write-Host ""
Write-Host "🚀 啟動系統..." -ForegroundColor Cyan
Write-Host "💡 按 Ctrl+C 可停止系統" -ForegroundColor Yellow
Write-Host "🌐 Web 介面: http://localhost:7860" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Magenta
Write-Host ""

# 選擇執行方式
$scriptPath = ""
if (Test-Path "run_simple.py") {
    $scriptPath = "run_simple.py"
} elseif (Test-Path "main.py") {
    $scriptPath = "main.py"
} else {
    Write-Host "❌ 未找到可執行的 Python 腳本" -ForegroundColor Red
    if (-not $Quiet) { 
        Read-Host "按 Enter 鍵退出" 
    }
    exit 1
}

Write-Host "執行: python $scriptPath" -ForegroundColor White
Write-Host ""

try {
    # 啟動 Python 程式
    & python $scriptPath
} catch {
    Write-Host ""
    Write-Host "❌ 系統啟動失敗: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "請檢查 Python 環境和依賴套件是否正確安裝" -ForegroundColor Yellow
} finally {
    Write-Host ""
    Write-Host "👋 系統已停止" -ForegroundColor Cyan
    if (-not $Quiet) {
        Read-Host "按 Enter 鍵退出"
    }
}

