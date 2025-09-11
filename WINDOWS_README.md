# Windows 使用說明

## 🚀 快速開始

### 1. 系統需求
- Windows 10/11
- Python 3.8 或更高版本
- 至少 4GB 可用記憶體

### 2. 安裝步驟

#### 方法一：一鍵安裝（推薦）
1. 下載專案到本地
2. 雙擊執行 `install_windows.bat`
3. 等待安裝完成

#### 方法二：手動安裝
```cmd
# 安裝依賴套件
pip install pyyaml loguru watchdog pydantic fastapi uvicorn gradio requests

# 建立目錄
mkdir data\documents
mkdir data\vector_db
mkdir logs
```

### 3. 啟動系統
1. 雙擊執行 `start_windows.bat`
2. 等待系統啟動（約 10-30 秒）
3. 開啟瀏覽器訪問 http://localhost:7860

### 4. 使用方法

#### 上傳文件
1. 將文件複製到 `data\documents` 資料夾
2. 或在網頁介面中使用「文件管理」頁面上傳
3. 系統會自動處理並建立索引

#### 智能問答
1. 在「智能問答」頁面輸入問題
2. AI 會根據您的知識庫回答
3. 支援繁體中文問答

#### 系統管理
1. 在「系統狀態」頁面查看運行狀態
2. 可以手動同步文件
3. 查看知識庫統計資訊

## 📁 支援的檔案格式

- **TXT**: 純文字檔案
- **PDF**: PDF 文件（需要額外安裝 pypdf2）
- **DOCX**: Word 文件（需要額外安裝 python-docx）
- **CSV**: 逗號分隔值檔案

## ⚙️ 配置說明

主要配置檔案：`config\config.yaml`

### 常用設定
```yaml
# Web UI 設定
web_ui:
  host: "0.0.0.0"      # 監聽地址
  port: 7860           # 埠號
  language: "zh-TW"    # 介面語言

# 知識庫設定
knowledge_base:
  documents_dir: "./data/documents"  # 文件資料夾
  auto_sync: true                    # 自動同步
  chunk_size: 1000                   # 文本切分大小

# RAG 設定
rag:
  retrieval_k: 5              # 檢索文件數量
  similarity_threshold: 0.1   # 相似度閾值
```

## 🔧 進階功能

### 安裝完整 PDF 支援
```cmd
pip install pypdf2 pdfplumber
```

### 安裝完整 DOCX 支援
```cmd
pip install python-docx
```

### 安裝向量資料庫支援
```cmd
pip install chromadb sentence-transformers
```

## 🐛 常見問題

### Q: 系統啟動失敗
A: 檢查以下項目：
1. Python 版本是否為 3.8+
2. 是否已安裝所有依賴套件
3. 埠號 7860 是否被其他程式佔用

### Q: 無法處理 PDF 檔案
A: 執行以下命令安裝 PDF 支援：
```cmd
pip install pypdf2
```

### Q: 中文顯示亂碼
A: 確保：
1. 檔案編碼為 UTF-8
2. 命令提示字元支援 UTF-8（執行 `chcp 65001`）

### Q: 記憶體不足
A: 調整配置檔案中的 `chunk_size` 參數，減少到 500 或更小

## 📞 技術支援

如遇到問題，請：
1. 檢查 `logs\system.log` 日誌檔案
2. 在 GitHub 提交 Issue
3. 提供錯誤訊息和系統資訊

## 🔄 更新系統

1. 下載最新版本
2. 備份 `data` 和 `config` 資料夾
3. 替換程式檔案
4. 重新執行 `install_windows.bat`

## 🎯 效能優化

### 提升檢索速度
- 減少 `retrieval_k` 數值
- 提高 `similarity_threshold` 數值
- 定期清理不需要的文件

### 節省記憶體
- 減少 `chunk_size` 數值
- 限制同時處理的文件數量
- 關閉不必要的功能

