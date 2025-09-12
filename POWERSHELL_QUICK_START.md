# PowerShell 快速開始指南

## 🚨 重要：執行策略設定

在執行任何 PowerShell 腳本之前，請先設定執行策略：

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**注意**：請分開執行，不要複製貼上整行！

## 🚀 快速開始

### 步驟 1：下載專案
```powershell
git clone https://github.com/xx455157/local-ai-knowledge-base.git
cd local-ai-knowledge-base
```

### 步驟 2：設定執行策略
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 步驟 3：執行安裝
```powershell
.\Install-Simple.ps1
```

### 步驟 4：啟動系統
```powershell
.\Start-Simple.ps1
```

### 步驟 5：訪問系統
開啟瀏覽器訪問：http://localhost:7860

## 📁 檔案說明

### 簡化版腳本（推薦）
- `Install-Simple.ps1` - 簡化版安裝腳本
- `Start-Simple.ps1` - 簡化版啟動腳本

### 完整版腳本
- `Install.ps1` - 完整安裝腳本（包含自動下載 Python）
- `Start.ps1` - 完整啟動腳本
- `Setup.ps1` - 簡單設定腳本

### Python 腳本
- `run_simple.py` - Python 直接執行
- `main.py` - 完整主程式

## 🐛 常見問題

### Q1: 執行策略錯誤
```
無法載入檔案，因為這個系統上已停用指令碼執行。
```

**解決方法**：
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Q2: Python 未找到
```
❌ 未找到 Python
```

**解決方法**：
1. 前往 https://www.python.org/downloads/
2. 下載並安裝 Python 3.8+
3. 安裝時勾選 "Add Python to PATH"

### Q3: 套件安裝失敗
```
⚠️ 某些套件可能未正確安裝
```

**解決方法**：
```powershell
python -m pip install --upgrade pip
python -m pip install pyyaml loguru watchdog pydantic fastapi uvicorn gradio requests
```

### Q4: 中文亂碼
**解決方法**：
使用 PowerShell 而不是命令提示字元（cmd）

## 💡 使用技巧

### 檢查 PowerShell 版本
```powershell
$PSVersionTable.PSVersion
```

### 檢查 Python 安裝
```powershell
python --version
pip --version
```

### 手動安裝套件
```powershell
pip install pyyaml loguru watchdog pydantic fastapi uvicorn gradio requests
```

### 測試腳本
```powershell
.\Test-Scripts.ps1
```

## 🔧 進階設定

### 永久設定執行策略
```powershell
# 以管理員身份執行 PowerShell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned
```

### 檢查執行策略
```powershell
Get-ExecutionPolicy -List
```

### 臨時繞過執行策略
```powershell
PowerShell -ExecutionPolicy Bypass -File .\Install-Simple.ps1
```

## 📞 技術支援

如果遇到問題，請：

1. 檢查 PowerShell 版本（建議 5.1+）
2. 確認執行策略已正確設定
3. 確認 Python 已正確安裝
4. 查看錯誤訊息並參考常見問題

### 收集系統資訊
```powershell
# PowerShell 版本
$PSVersionTable

# Python 資訊
python --version
pip --version

# 執行策略
Get-ExecutionPolicy -List
```

## 🎯 成功標誌

安裝成功後，您應該看到：
- ✅ Python 環境正常
- ✅ 所有套件驗證成功
- ✅ 建立必要目錄
- ✅ 建立範例文件
- 🌐 Web 介面可在 http://localhost:7860 訪問

