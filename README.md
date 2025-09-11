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
- Python 3.8+
- Git
- 至少 8GB RAM（推薦 16GB）

### Linux 環境
- Ubuntu 18.04+ / CentOS 7+
- Python 3.8+
- Git
- 至少 8GB RAM（推薦 16GB）

## 🛠️ 安裝方式

### Windows 一鍵安裝
```bash
# 下載專案
git clone https://github.com/your-username/local-ai-knowledge-base.git
cd local-ai-knowledge-base

# 執行安裝腳本
install_windows.bat
```

### Linux 一鍵安裝
```bash
# 下載專案
git clone https://github.com/your-username/local-ai-knowledge-base.git
cd local-ai-knowledge-base

# 執行安裝腳本
chmod +x install_linux.sh
./install_linux.sh
```

### Docker 部署
```bash
# 使用 Docker Compose
docker-compose up -d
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

# AI 模型設定
ai_model:
  provider: "ollama"
  model_name: "llama3.1:8b"
  api_base: "http://localhost:11434"

# Web UI 設定
web_ui:
  host: "0.0.0.0"
  port: 7860
```

## 🚀 快速開始

1. **安裝系統**
   ```bash
   # Windows
   install_windows.bat
   
   # Linux
   ./install_linux.sh
   ```

2. **啟動服務**
   ```bash
   # Windows
   start_services.bat
   
   # Linux
   ./start_services.sh
   ```

3. **訪問 Web UI**
   - 開啟瀏覽器訪問：http://localhost:7860

4. **上傳文件**
   - 將文件放入 `data/documents` 資料夾
   - 系統會自動處理並建立索引

5. **開始問答**
   - 在 Web UI 中輸入問題
   - AI 會基於您的知識庫回答

## 🔌 Cursor MCP 串接

1. **安裝 MCP 插件**
   - 將 `mcp/cursor_plugin.json` 複製到 Cursor 插件目錄

2. **配置 Cursor**
   - 在 Cursor 設定中啟用 MCP 插件
   - 設定 MCP 伺服器地址：`http://localhost:8001`

3. **使用工具**
   - `ingest_docs`：匯入文件到知識庫
   - `query_docs`：查詢知識庫內容

## 📁 專案結構

```
local-ai-knowledge-base/
├── src/                    # 原始碼
│   ├── core/              # 核心模組
│   ├── knowledge/         # 知識庫模組
│   ├── ai/                # AI 模型模組
│   ├── mcp/               # MCP 插件
│   └── ui/                # Web UI
├── data/                  # 資料目錄
│   ├── documents/         # 文件資料夾
│   └── vector_db/         # 向量資料庫
├── config/                # 配置檔案
├── scripts/               # 安裝腳本
├── tests/                 # 測試檔案
└── docs/                  # 文件
```

## 🧪 測試

```bash
# 執行核心模組測試
python test_core.py

# 執行完整測試
python -m pytest tests/
```

## 📖 開發狀態

- [x] 專案架構設計與核心模組開發
- [ ] 知識庫與向量資料庫實作
- [ ] 本地 AI 模型整合與 API 介面
- [ ] MCP 插件開發
- [ ] Web UI 介面開發
- [ ] 一鍵安裝腳本與 Docker 配置
- [ ] 測試與文件撰寫
- [ ] 專案打包與交付

## 🤝 貢獻

歡迎提交 Issue 和 Pull Request！

## 📄 授權

MIT License

## 📞 支援

如有問題，請提交 Issue 或聯繫開發者。

