# PowerShell 腳本測試檔案
# 用於驗證腳本語法和基本功能

Write-Host "測試 PowerShell 腳本..." -ForegroundColor Green

# 測試基本函數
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

# 測試 UTF-8 編碼
Write-Info "測試 UTF-8 編碼支援..."
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8
Write-Success "UTF-8 編碼設定完成"

# 測試檔案檢查
Write-Info "測試檔案檢查功能..."
if (Test-Path "main.py") {
    Write-Success "找到 main.py 檔案"
} else {
    Write-Error "未找到 main.py 檔案"
}

# 測試 Python 檢查
Write-Info "測試 Python 檢查功能..."
try {
    $pythonVersion = python --version 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Success "Python 可用: $pythonVersion"
    } else {
        Write-Error "Python 不可用"
    }
} catch {
    Write-Error "Python 檢查失敗: $($_.Exception.Message)"
}

# 測試目錄建立
Write-Info "測試目錄建立功能..."
$testDir = "test_temp_dir"
try {
    if (-not (Test-Path $testDir)) {
        New-Item -ItemType Directory -Path $testDir -Force | Out-Null
        Write-Success "成功建立測試目錄"
    }
    Remove-Item $testDir -Force
    Write-Success "成功清理測試目錄"
} catch {
    Write-Error "目錄操作失敗: $($_.Exception.Message)"
}

Write-Success "腳本測試完成！"

