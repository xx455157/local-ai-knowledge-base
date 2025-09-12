# 本地 AI 知識庫 - PowerShell 啟動腳本

param(
    [switch]$Quiet,
    [switch]$NoBrowser
)

# 設定 UTF-8 編碼
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8

# 設定環境變數
$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONUTF8 = "1"

# 顏色輸出函數
function Write-ColorOutput {
    param(
        [string]$Message,
        [string]$Color = "White"
    )
    Write-Host $Message -ForegroundColor $Color
}

function Write-Success {
    param([string]$Message)
    Write-ColorOutput "✅ $Message" "Green"
}

function Write-Error {
    param([string]$Message)
    Write-ColorOutput "❌ $Message" "Red"
}

function Write-Info {
    param([string]$Message)
    Write-ColorOutput "ℹ️ $Message" "Cyan"
}

# 主要啟動函數
function Start-LocalAIKnowledgeBase {
    Write-ColorOutput "🤖 本地 AI 知識庫與推理環境" "Magenta"
    Write-ColorOutput "========================================" "Magenta"
    Write-Host ""
    
    # 檢查是否在正確目錄
    if (-not (Test-Path "main.py") -and -not (Test-Path "run_simple.py")) {
        Write-Error "未找到主程式檔案"
        Write-Info "請確認您在正確的專案目錄中"
        if (-not $Quiet) { Read-Host "按 Enter 鍵退出" }
        exit 1
    }
    
    # 檢查 Python
    try {
        $pythonVersion = python --version 2>$null
        if ($LASTEXITCODE -ne 0) {
            throw "Python not found"
        }
        Write-Success "Python 環境正常"
        Write-Info $pythonVersion
    } catch {
        Write-Error "未找到 Python"
        Write-Info "請先執行 Install.ps1 安裝 Python 和依賴套件"
        if (-not $Quiet) { Read-Host "按 Enter 鍵退出" }
        exit 1
    }
    
    Write-Host ""
    Write-Info "🚀 啟動系統..."
    Write-Info "💡 按 Ctrl+C 可停止系統"
    Write-Info "🌐 Web 介面: http://localhost:7860"
    Write-ColorOutput "========================================" "Magenta"
    Write-Host ""
    
    # 選擇執行方式
    if (Test-Path "run_simple.py") {
        $scriptPath = "run_simple.py"
    } else {
        $scriptPath = "main.py"
    }
    
    # 啟動瀏覽器（如果未禁用）
    if (-not $NoBrowser) {
        Start-Job -ScriptBlock {
            Start-Sleep -Seconds 5
            Start-Process "http://localhost:7860"
        } | Out-Null
    }
    
    try {
        # 啟動 Python 程式
        python $scriptPath
    } catch {
        Write-Error "系統啟動失敗: $($_.Exception.Message)"
        Write-Info "請檢查 Python 環境和依賴套件是否正確安裝"
    } finally {
        Write-Host ""
        Write-Info "👋 系統已停止"
        if (-not $Quiet) {
            Read-Host "按 Enter 鍵退出"
        }
    }
}

# 主程式入口
try {
    Start-LocalAIKnowledgeBase
} catch {
    Write-Error "啟動過程中發生錯誤: $($_.Exception.Message)"
    if (-not $Quiet) {
        Read-Host "按 Enter 鍵退出"
    }
    exit 1
}

