# 本地 AI 知識庫 - PowerShell 一鍵安裝腳本
# 支援自動下載和安裝 Python 及所有依賴

param(
    [switch]$SkipPython,
    [switch]$Quiet
)

# 設定 UTF-8 編碼
try {
    [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
    $OutputEncoding = [System.Text.Encoding]::UTF8
} catch {
    # 忽略編碼設定錯誤，繼續執行
}

# 顏色輸出函數
function Write-ColorOutput {
    param(
        [string]$Message,
        [string]$Color = "White"
    )
    try {
        Write-Host $Message -ForegroundColor $Color
    } catch {
        Write-Host $Message
    }
}

function Write-Success {
    param([string]$Message)
    Write-ColorOutput "✅ $Message" "Green"
}

function Write-Error {
    param([string]$Message)
    Write-ColorOutput "❌ $Message" "Red"
}

function Write-Warning {
    param([string]$Message)
    Write-ColorOutput "⚠️ $Message" "Yellow"
}

function Write-Info {
    param([string]$Message)
    Write-ColorOutput "ℹ️ $Message" "Cyan"
}

# 檢查管理員權限
function Test-Administrator {
    $currentUser = [Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = New-Object Security.Principal.WindowsPrincipal($currentUser)
    return $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

# 主要安裝函數
function Install-LocalAIKnowledgeBase {
    Write-ColorOutput "========================================" "Magenta"
    Write-ColorOutput "本地 AI 知識庫 - PowerShell 一鍵安裝" "Magenta"
    Write-ColorOutput "========================================" "Magenta"
    Write-Host ""
    
    Write-Info "本腳本將自動安裝所有必要的依賴，包括 Python"
    Write-Host ""
    
    # 檢查管理員權限
    if (-not (Test-Administrator)) {
        Write-Warning "建議以管理員身份執行此腳本以確保完整安裝"
        Write-Info "請右鍵點擊 PowerShell，選擇「以系統管理員身分執行」"
        Write-Host ""
        if (-not $Quiet) {
            $continue = Read-Host "按 Enter 繼續以當前權限安裝，或按 Ctrl+C 取消"
        }
    }
    
    # 檢查是否在正確目錄
    if (-not (Test-Path "main.py")) {
        Write-Error "請確認您在正確的專案目錄中執行此腳本"
        Write-Info "目錄中應包含 main.py 檔案"
        if (-not $Quiet) { Read-Host "按 Enter 鍵退出" }
        exit 1
    }
    
    # 步驟 1: 檢查 Python
    Write-Info "[步驟 1/5] 檢查 Python 環境..."
    
    if (-not $SkipPython) {
        try {
            $pythonVersion = python --version 2>$null
            if ($LASTEXITCODE -eq 0) {
                Write-Success "Python 已安裝: $pythonVersion"
            } else {
                throw "Python not found"
            }
        } catch {
            Write-Warning "Python 未安裝，開始自動安裝..."
            Install-Python
        }
    } else {
        Write-Info "跳過 Python 檢查（使用 -SkipPython 參數）"
    }
    
    # 步驟 2: 安裝 Python 套件
    Write-Info "[步驟 2/5] 安裝 Python 套件..."
    Install-PythonPackages
    
    # 步驟 3: 建立環境
    Write-Info "[步驟 3/5] 建立執行環境..."
    Setup-Environment
    
    # 步驟 4: 建立快捷方式
    Write-Info "[步驟 4/5] 建立快捷方式..."
    Create-Shortcuts
    
    # 步驟 5: 驗證安裝
    Write-Info "[步驟 5/5] 驗證安裝..."
    Test-Installation
    
    # 安裝完成
    Show-CompletionMessage
}

# 安裝 Python
function Install-Python {
    $pythonVersion = "3.11.9"
    $pythonUrl = "https://www.python.org/ftp/python/$pythonVersion/python-$pythonVersion-amd64.exe"
    $installerPath = "python_installer.exe"
    
    Write-Info "下載 Python $pythonVersion..."
    Write-Info "正在從 python.org 下載，請稍候..."
    
    try {
        # 使用 Invoke-WebRequest 下載
        Invoke-WebRequest -Uri $pythonUrl -OutFile $installerPath -UseBasicParsing
        Write-Success "Python 下載完成"
    } catch {
        Write-Error "Python 下載失敗: $($_.Exception.Message)"
        Write-Info "請檢查網路連線或手動下載 Python："
        Write-Info "https://www.python.org/downloads/"
        if (-not $Quiet) { Read-Host "按 Enter 鍵退出" }
        exit 1
    }
    
    Write-Info "安裝 Python..."
    Write-Info "正在安裝 Python，這可能需要幾分鐘..."
    
    try {
        # 靜默安裝 Python
        $process = Start-Process -FilePath $installerPath -ArgumentList "/quiet", "InstallAllUsers=1", "PrependPath=1", "Include_pip=1" -Wait -PassThru
        
        if ($process.ExitCode -eq 0) {
            Write-Success "Python 安裝成功"
        } else {
            throw "Python installation failed with exit code: $($process.ExitCode)"
        }
    } catch {
        Write-Error "Python 安裝失敗: $($_.Exception.Message)"
        Write-Info "請手動安裝 Python 並確保勾選「Add Python to PATH」"
        Write-Info "下載地址：https://www.python.org/downloads/"
        if (-not $Quiet) { Read-Host "按 Enter 鍵退出" }
        exit 1
    } finally {
        # 清理安裝檔
        if (Test-Path $installerPath) {
            Remove-Item $installerPath -Force
        }
    }
    
    # 重新載入環境變數
    $env:Path = [System.Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path", "User")
    
    # 驗證安裝
    try {
        $pythonVersion = python --version 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Success "Python 驗證成功: $pythonVersion"
        } else {
            throw "Python verification failed"
        }
    } catch {
        Write-Error "Python 安裝可能失敗，請重新啟動 PowerShell 後再試"
        if (-not $Quiet) { Read-Host "按 Enter 鍵退出" }
        exit 1
    }
}

# 安裝 Python 套件
function Install-PythonPackages {
    Write-Info "升級 pip..."
    try {
        python -m pip install --upgrade pip --quiet
        Write-Success "pip 升級完成"
    } catch {
        Write-Warning "pip 升級可能有問題，繼續安裝套件..."
    }
    
    $packages = @(
        "pyyaml",
        "loguru", 
        "watchdog",
        "pydantic",
        "fastapi",
        "uvicorn",
        "gradio",
        "requests",
        "pypdf2",
        "python-docx"
    )
    
    Write-Info "安裝 Python 套件..."
    foreach ($package in $packages) {
        Write-Host "  - 安裝 $package..." -NoNewline
        try {
            python -m pip install $package --quiet
            Write-ColorOutput " ✅" "Green"
        } catch {
            Write-ColorOutput " ⚠️" "Yellow"
            Write-Warning "套件 $package 安裝可能有問題，但系統仍可能正常運作"
        }
    }
    
    Write-Success "Python 套件安裝完成"
}

# 設定環境
function Setup-Environment {
    # 建立目錄
    $directories = @("data", "data\documents", "data\vector_db", "logs")
    
    foreach ($dir in $directories) {
        if (-not (Test-Path $dir)) {
            New-Item -ItemType Directory -Path $dir -Force | Out-Null
            Write-Info "建立目錄: $dir"
        }
    }
    
    # 建立範例文件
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

使用方法：
1. 將文件放入 data\documents 資料夾
2. 在網頁介面中輸入問題
3. AI 會根據文件內容回答問題
"@
        
        $sampleContent | Out-File -FilePath $sampleFile -Encoding UTF8
        Write-Success "建立範例文件: $sampleFile"
    }
    
    Write-Success "執行環境設定完成"
}

# 建立快捷方式
function Create-Shortcuts {
    $currentDir = Get-Location
    $desktopPath = [Environment]::GetFolderPath("Desktop")
    
    # 建立桌面快捷方式
    $shortcutPath = Join-Path $desktopPath "本地AI知識庫.lnk"
    $targetPath = Join-Path $currentDir "Start.ps1"
    
    try {
        $WshShell = New-Object -comObject WScript.Shell
        $Shortcut = $WshShell.CreateShortcut($shortcutPath)
        $Shortcut.TargetPath = "powershell.exe"
        $Shortcut.Arguments = "-ExecutionPolicy Bypass -File `"$targetPath`""
        $Shortcut.WorkingDirectory = $currentDir
        $Shortcut.Description = "本地 AI 知識庫與推理環境"
        $Shortcut.Save()
        
        Write-Success "桌面快捷方式已建立"
    } catch {
        Write-Warning "建立桌面快捷方式失敗: $($_.Exception.Message)"
    }
}

# 測試安裝
function Test-Installation {
    try {
        $testResult = python -c "import yaml, loguru, watchdog, pydantic, fastapi, gradio; print('所有套件驗證成功')" 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Success $testResult
        } else {
            throw "Package verification failed"
        }
    } catch {
        Write-Warning "某些套件可能未正確安裝，但系統仍可能正常運作"
    }
}

# 顯示完成訊息
function Show-CompletionMessage {
    Write-Host ""
    Write-ColorOutput "========================================" "Magenta"
    Write-ColorOutput "🎉 一鍵安裝完成！" "Green"
    Write-ColorOutput "========================================" "Magenta"
    Write-Host ""
    
    Write-ColorOutput "📋 安裝摘要：" "Cyan"
    Write-Success "Python 環境已安裝並配置"
    Write-Success "所有必要套件已安裝"
    Write-Success "執行環境已建立"
    Write-Success "範例文件已建立"
    Write-Success "桌面快捷方式已建立"
    Write-Host ""
    
    Write-ColorOutput "🚀 啟動方式：" "Cyan"
    Write-Info "1. 雙擊桌面上的「本地AI知識庫」快捷方式"
    Write-Info "2. 或執行：.\Start.ps1"
    Write-Info "3. 或執行：python run_simple.py"
    Write-Host ""
    
    Write-ColorOutput "🌐 啟動後訪問：http://localhost:7860" "Yellow"
    Write-Host ""
    
    Write-ColorOutput "📁 使用說明：" "Cyan"
    Write-Info "- 將文件放入 data\documents 資料夾"
    Write-Info "- 系統會自動處理並建立索引"
    Write-Info "- 在網頁介面中與 AI 對話"
    Write-Host ""
    
    Write-ColorOutput "現在您可以開始使用本地 AI 知識庫了！" "Green"
    Write-Host ""
    
    if (-not $Quiet) {
        Read-Host "按 Enter 鍵退出"
    }
}

# 主程式入口
try {
    Install-LocalAIKnowledgeBase
} catch {
    Write-Error "安裝過程中發生錯誤: $($_.Exception.Message)"
    Write-Info "請檢查網路連線和系統權限，或手動安裝相關依賴"
    if (-not $Quiet) {
        Read-Host "按 Enter 鍵退出"
    }
    exit 1
}

