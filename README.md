# 本地 AI 知識庫與推理環境

一鍵部署本地 AI 知識庫與推理環境，支援 Cursor MCP 串接。

## 🚀 功能特色

### 📚 知識庫功能
- 支援匯入 txt、pdf、docx、csv 檔案
- 使用 Embedding 模型將內容切分並存入向量資料庫
- 使用 ChromaDB 進行高效檢索
- 自動同步指定資料夾（新增或修改檔案自動更新）

### 🤖 本地 AI 模型
- 支援 Ollama 執行 LLaMA3 / Qwen2.5 / DeepSeek-R1
- 提供 OpenAI API 相容介面
- Windows 和 Linux 一鍵安裝
- Docker 容器化部署

### 🔌 MCP 插件
- 提供 `ingest_docs` 工具：將指定資料夾的檔案嵌入到向量資料庫
- 提供 `query_docs` 工具：查詢知識庫並回傳檢索結果
- 與 Cursor 無縫串接，讓 AI 在寫程式時可以即時查詢本地知識庫

### 🖥️ Web UI 介面
- 簡潔的 Web 介面（Gradio）
- 支援繁體中文問答
- 可輸出 SQL、VB6、C# 程式碼格式
- 系統控制面板（啟動/停止服務）

## 📋 系統需求

### Windows 環境
- Windows 10/11
- 至少 4GB RAM（推薦 8GB）
- 網路連線（用於下載依賴）

### Linux 環境
- Ubuntu 18.04+ / CentOS 7+
- Python 3.8+
- 至少 4GB RAM（推薦 8GB）

## 🛠️ 安裝方式

### Windows 真正一鍵安裝（推薦）
```powershell
# 下載專案
git clone https://github.com/xx455157/local-ai-knowledge-base.git
cd local-ai-knowledge-base

# 一鍵安裝（包含 Python 和所有依賴）
.\Install.ps1
```

### Windows 簡單安裝
```powershell
# 如果已有 Python
.\Setup.ps1
```

### Windows 啟動系統
```powershell
# 啟動系統
.\Start.ps1
```

### Linux 安裝
```bash
# 安裝依賴
pip3 install pyyaml loguru watchdog pydantic fastapi uvicorn gradio requests

# 啟動系統
python3 run_simple.py
```

## ⚙️ 配置說明

主要配置檔案：`config/config.yaml`

```yaml
# 系統設定
system:
  name: "Local AI Knowledge Base"
  version: "1.0.0"

# 知識庫設定
knowledge_base:
  documents_dir: "./data/documents"  # 文件資料夾
  auto_sync: true                    # 自動同步
  supported_formats: ["txt", "pdf", "docx", "csv"]

# Web UI 設定
web_ui:
  host: "0.0.0.0"
  port: 7860
```

## 🚀 快速開始

1. **一鍵安裝**
   ```powershell
   # Windows
   .\Install.ps1
   
   # Linux
   python3 run_simple.py
   ```

2. **訪問 Web UI**
   - 開啟瀏覽器訪問：http://localhost:7860

3. **上傳文件**
   - 將文件放入 `data/documents` 資料夾
   - 系統會自動處理並建立索引

4. **開始問答**
   - 在 Web UI 中輸入問題
   - AI 會基於您的知識庫回答

## 📁 專案結構

```
local-ai-knowledge-base/
├── Install.ps1             # Windows 一鍵安裝（推薦）
├── Start.ps1               # Windows 啟動腳本
├── Setup.ps1               # Windows 簡單設定
├── run_simple.py          # Python 直接執行
├── main.py               # 完整主程式
├── src/                  # 原始碼
│   ├── core/            # 核心模組
│   ├── knowledge/       # 知識庫模組
│   ├── ai/              # AI 模型模組
│   ├── mcp/             # MCP 插件
│   └── ui/              # Web UI
├── data/                # 資料目錄
│   ├── documents/       # 文件資料夾
│   └── vector_db/       # 向量資料庫
├── config/              # 配置檔案
└── docs/                # 文件
```

## 🧪 測試

```bash
# 執行核心模組測試
python test_core.py
```

## 🐛 常見問題

### Q: 中文顯示亂碼？
A: 使用 `.\Install.ps1`，已包含 UTF-8 設定

### Q: 無法處理 PDF 檔案？
A: 一鍵安裝已包含 PDF 支援，或手動安裝：`pip install pypdf2`

### Q: 埠號被佔用？
A: 修改 `config/config.yaml` 中的 `web_ui.port`

### Q: PowerShell 執行策略錯誤？
A: 執行 `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

## 📖 開發狀態

- [x] 專案架構設計與核心模組開發
- [x] 知識庫與向量資料庫實作
- [x] Web UI 介面開發
- [x] Windows 一鍵安裝腳本
- [ ] 本地 AI 模型整合與 API 介面
- [ ] MCP 插件開發
- [ ] Docker 配置
- [ ] 完整測試與文件

## 🤝 貢獻

歡迎提交 Issue 和 Pull Request！

## 📄 授權

MIT License

## 📞 支援

如有問題，請提交 Issue 或查看 `WINDOWS_INSTALL_GUIDE.md`。

