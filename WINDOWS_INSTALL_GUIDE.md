# Windows 安裝指南

## 🎯 快速開始（推薦）

### 1. 下載專案
```cmd
git clone https://github.com/xx455157/local-ai-knowledge-base.git
cd local-ai-knowledge-base
```

### 2. 一鍵安裝
雙擊執行 `setup_windows.bat`

### 3. 啟動系統
雙擊執行 `run_windows.bat`

### 4. 開啟瀏覽器
訪問 http://localhost:7860

---

## 🔧 詳細安裝步驟

### 步驟 1: 安裝 Python
1. 前往 https://www.python.org/downloads/
2. 下載 Python 3.8 或更高版本
3. **重要**: 安裝時勾選 "Add Python to PATH"
4. **重要**: 安裝時勾選 "Install pip"

### 步驟 2: 驗證安裝
開啟命令提示字元（cmd），執行：
```cmd
python --version
pip --version
```

### 步驟 3: 下載專案
```cmd
git clone https://github.com/xx455157/local-ai-knowledge-base.git
cd local-ai-knowledge-base
```

### 步驟 4: 執行安裝腳本
```cmd
setup_windows.bat
```

### 步驟 5: 啟動系統
```cmd
run_windows.bat
```

---

## 📁 可用的執行檔案

| 檔案名稱 | 用途 | 說明 |
|---------|------|------|
| `setup_windows.bat` | 完整安裝 | 安裝所有依賴套件和設定環境 |
| `run_windows.bat` | 快速啟動 | 簡單的啟動腳本 |
| `install_windows.bat` | 基本安裝 | 基本的安裝腳本 |
| `start_windows.bat` | 基本啟動 | 基本的啟動腳本 |
| `run_simple.py` | Python 直接執行 | 用 Python 直接執行 |
| `main.py` | 主程式 | 完整的主程式 |

---

## 🐛 常見問題解決

### Q1: 出現中文亂碼
**解決方法:**
1. 確保命令提示字元支援 UTF-8：
   ```cmd
   chcp 65001
   ```
2. 使用 `setup_windows.bat` 而不是其他腳本

### Q2: 'python' 不是內部或外部命令
**解決方法:**
1. 重新安裝 Python，確保勾選 "Add Python to PATH"
2. 或手動添加 Python 到系統 PATH
3. 重新啟動命令提示字元

### Q3: pip 安裝套件失敗
**解決方法:**
1. 升級 pip：
   ```cmd
   python -m pip install --upgrade pip
   ```
2. 使用國內鏡像：
   ```cmd
   pip install -i https://pypi.tuna.tsinghua.edu.cn/simple/ 套件名稱
   ```

### Q4: 埠號 7860 被佔用
**解決方法:**
1. 修改 `config/config.yaml` 中的 `web_ui.port`
2. 或關閉佔用該埠號的程式

### Q5: 無法處理 PDF 或 DOCX 檔案
**解決方法:**
安裝額外套件：
```cmd
pip install pypdf2 python-docx
```

---

## ⚙️ 系統配置

### 配置檔案位置
`config/config.yaml`

### 常用配置項目
```yaml
# Web UI 設定
web_ui:
  host: "0.0.0.0"
  port: 7860
  language: "zh-TW"

# 知識庫設定
knowledge_base:
  documents_dir: "./data/documents"
  auto_sync: true
  chunk_size: 1000

# RAG 設定
rag:
  retrieval_k: 5
  similarity_threshold: 0.1
```

---

## 📊 效能優化

### 記憶體不足時
1. 減少 `chunk_size` 到 500
2. 減少 `retrieval_k` 到 3
3. 提高 `similarity_threshold` 到 0.3

### 提升檢索速度
1. 安裝向量資料庫：
   ```cmd
   pip install chromadb sentence-transformers
   ```
2. 定期清理不需要的文件

---

## 🔄 更新系統

### 方法 1: Git 更新
```cmd
git pull origin master
setup_windows.bat
```

### 方法 2: 重新下載
1. 備份 `data` 和 `config` 資料夾
2. 下載新版本
3. 還原備份的資料夾
4. 執行 `setup_windows.bat`

---

## 📞 技術支援

### 日誌檔案位置
- 系統日誌: `logs/system.log`
- 錯誤日誌: 命令提示字元輸出

### 回報問題時請提供
1. Windows 版本
2. Python 版本
3. 錯誤訊息截圖
4. 日誌檔案內容

### 聯繫方式
- GitHub Issues: https://github.com/xx455157/local-ai-knowledge-base/issues
- 提供詳細的錯誤資訊和系統環境

