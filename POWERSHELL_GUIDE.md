# PowerShell 使用指南

## 🚀 快速開始

### 方法一：真正一鍵安裝（推薦）
```powershell
# 1. 下載專案
git clone https://github.com/xx455157/local-ai-knowledge-base.git
cd local-ai-knowledge-base

# 2. 執行一鍵安裝
.\Install.ps1

# 3. 啟動系統
.\Start.ps1
```

### 方法二：簡單安裝（已有 Python）
```powershell
# 1. 簡單設定
.\Setup.ps1

# 2. 啟動系統
.\Start.ps1
```

## 📋 PowerShell 腳本說明

### Install.ps1 - 完整安裝腳本
**功能**：
- 自動檢測並下載安裝 Python 3.11.9
- 自動安裝所有必要的 Python 套件
- 建立執行環境和範例檔案
- 建立桌面快捷方式
- 完整的錯誤處理和進度顯示

**參數**：
- `-SkipPython`: 跳過 Python 安裝檢查
- `-Quiet`: 靜默模式，不等待用戶輸入

**使用範例**：
```powershell
# 標準安裝
.\Install.ps1

# 跳過 Python 檢查
.\Install.ps1 -SkipPython

# 靜默安裝
.\Install.ps1 -Quiet
```

### Start.ps1 - 啟動腳本
**功能**：
- 檢查 Python 環境
- 啟動本地 AI 知識庫系統
- 自動開啟瀏覽器（可選）
- 優雅的錯誤處理

**參數**：
- `-Quiet`: 靜默模式
- `-NoBrowser`: 不自動開啟瀏覽器

**使用範例**：
```powershell
# 標準啟動
.\Start.ps1

# 不開啟瀏覽器
.\Start.ps1 -NoBrowser

# 靜默啟動
.\Start.ps1 -Quiet
```

### Setup.ps1 - 簡單設定腳本
**功能**：
- 檢查現有 Python 環境
- 安裝必要的 Python 套件
- 建立基本執行環境

**參數**：
- `-Quiet`: 靜默模式

**使用範例**：
```powershell
# 標準設定
.\Setup.ps1

# 靜默設定
.\Setup.ps1 -Quiet
```

## ⚙️ PowerShell 執行策略

### 問題：無法執行 PowerShell 腳本
如果遇到執行策略錯誤，請執行以下命令：

```powershell
# 設定執行策略（推薦）
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 或者臨時繞過執行策略
PowerShell -ExecutionPolicy Bypass -File .\Install.ps1
```

### 執行策略說明
- `Restricted`: 預設策略，不允許執行任何腳本
- `RemoteSigned`: 允許執行本地腳本和已簽名的遠端腳本
- `Unrestricted`: 允許執行所有腳本（不推薦）

## 🎨 PowerShell 特色功能

### 彩色輸出
腳本使用彩色輸出提供更好的視覺體驗：
- 🟢 綠色：成功訊息
- 🔴 紅色：錯誤訊息
- 🟡 黃色：警告訊息
- 🔵 藍色：資訊訊息

### 進度顯示
安裝過程中會顯示詳細的進度資訊：
```
[步驟 1/5] 檢查 Python 環境...
✅ Python 已安裝: Python 3.11.9
[步驟 2/5] 安裝 Python 套件...
  - 安裝 pyyaml... ✅
  - 安裝 loguru... ✅
```

### 自動化功能
- 自動下載和安裝 Python
- 自動建立目錄結構
- 自動建立範例檔案
- 自動建立桌面快捷方式
- 自動開啟瀏覽器

## 🔧 進階使用

### 管理員權限
某些功能可能需要管理員權限：
```powershell
# 以管理員身份啟動 PowerShell
Start-Process PowerShell -Verb RunAs

# 然後執行安裝腳本
.\Install.ps1
```

### 自訂安裝路徑
```powershell
# 在特定目錄中安裝
cd "C:\MyProjects"
git clone https://github.com/xx455157/local-ai-knowledge-base.git
cd local-ai-knowledge-base
.\Install.ps1
```

### 批次操作
```powershell
# 一次性執行多個操作
.\Install.ps1 -Quiet; .\Start.ps1 -NoBrowser
```

## 🐛 故障排除

### 常見問題

#### 1. PowerShell 版本過舊
```powershell
# 檢查 PowerShell 版本
$PSVersionTable.PSVersion

# 建議使用 PowerShell 5.1 或更高版本
```

#### 2. 網路連線問題
```powershell
# 測試網路連線
Test-NetConnection www.python.org -Port 443

# 如果網路有問題，可以手動下載 Python
```

#### 3. 權限問題
```powershell
# 檢查當前用戶權限
[Security.Principal.WindowsIdentity]::GetCurrent().Name

# 以管理員身份執行
Start-Process PowerShell -Verb RunAs
```

#### 4. Python 環境衝突
```powershell
# 檢查 Python 安裝位置
where python

# 檢查 Python 版本
python --version

# 如有多個 Python 版本，可能需要手動指定
```

### 日誌和除錯

#### 啟用詳細輸出
```powershell
# 啟用 PowerShell 詳細輸出
$VerbosePreference = "Continue"
.\Install.ps1
```

#### 檢查錯誤
```powershell
# 檢查最後的錯誤
$Error[0]

# 清除錯誤記錄
$Error.Clear()
```

## 📞 技術支援

### 收集系統資訊
如需技術支援，請提供以下資訊：

```powershell
# 系統資訊
Get-ComputerInfo | Select-Object WindowsProductName, WindowsVersion, TotalPhysicalMemory

# PowerShell 版本
$PSVersionTable

# Python 資訊（如果已安裝）
python --version
pip --version

# 網路連線測試
Test-NetConnection www.python.org -Port 443
```

### 聯繫方式
- GitHub Issues: https://github.com/xx455157/local-ai-knowledge-base/issues
- 提供詳細的錯誤訊息和系統資訊

## 🔄 更新系統

### 更新專案
```powershell
# 拉取最新版本
git pull origin master

# 重新安裝依賴（如有需要）
.\Setup.ps1
```

### 更新 Python 套件
```powershell
# 更新所有套件
pip install --upgrade pyyaml loguru watchdog pydantic fastapi uvicorn gradio requests

# 或重新執行安裝
.\Install.ps1 -SkipPython
```

