# 本地 AI 知識庫 - PowerShell 簡單設定腳本
# 適用於已有 Python 環境的用戶

param(
    [switch]$Quiet
)

# 設定 UTF-8 編碼
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8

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

# 主要設定函數
function Setup-LocalAIKnowledgeBase {
    Write-ColorOutput "========================================" "Magenta"
    Write-ColorOutput "本地 AI 知識庫 - 簡單設定" "Magenta"
    Write-ColorOutput "========================================" "Magenta"
    Write-Host ""
    
    Write-Info "適用於已有 Python 環境的用戶"
    Write-Host ""
    
    # 檢查 Python
    Write-Info "[步驟 1/3] 檢查 Python 環境..."
    try {
        $pythonVersion = python --version 2>$null
        if ($LASTEXITCODE -ne 0) {
            throw "Python not found"
        }
        Write-Success "Python 環境正常: $pythonVersion"
    } catch {
        Write-Error "未找到 Python"
        Write-Info "請先安裝 Python 3.8+ 或執行 Install.ps1 進行完整安裝"
        if (-not $Quiet) { Read-Host "按 Enter 鍵退出" }
        exit 1
    }
    
    # 安裝套件
    Write-Info "[步驟 2/3] 安裝 Python 套件..."
    $packages = @(
        "pyyaml", "loguru", "watchdog", "pydantic",
        "fastapi", "uvicorn", "gradio", "requests"
    )
    
    foreach ($package in $packages) {
        Write-Host "  - 安裝 $package..." -NoNewline
        try {
            python -m pip install $package --quiet
            Write-ColorOutput " ✅" "Green"
        } catch {
            Write-ColorOutput " ⚠️" "Yellow"
        }
    }
    
    # 建立環境
    Write-Info "[步驟 3/3] 建立執行環境..."
    $directories = @("data", "data\documents", "data\vector_db", "logs")
    
    foreach ($dir in $directories) {
        if (-not (Test-Path $dir)) {
            New-Item -ItemType Directory -Path $dir -Force | Out-Null
        }
    }
    
    Write-Success "設定完成！"
    Write-Host ""
    Write-Info "使用方法："
    Write-Info "1. 執行 .\Start.ps1 啟動系統"
    Write-Info "2. 或執行 python run_simple.py"
    Write-Info "3. 訪問 http://localhost:7860"
    Write-Host ""
    
    if (-not $Quiet) {
        Read-Host "按 Enter 鍵退出"
    }
}

# 主程式入口
try {
    Setup-LocalAIKnowledgeBase
} catch {
    Write-Error "設定過程中發生錯誤: $($_.Exception.Message)"
    if (-not $Quiet) {
        Read-Host "按 Enter 鍵退出"
    }
    exit 1
}

