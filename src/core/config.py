"""
配置管理模組
負責載入和管理系統配置
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from pydantic import BaseModel, Field
from loguru import logger


class SystemConfig(BaseModel):
    """系統配置"""
    name: str = "Local AI Knowledge Base"
    version: str = "1.0.0"
    debug: bool = True
    log_level: str = "INFO"
    data_dir: str = "./data"


class KnowledgeBaseConfig(BaseModel):
    """知識庫配置"""
    name: str = "default_kb"
    documents_dir: str = "./data/documents"
    vector_db_dir: str = "./data/vector_db"
    auto_sync: bool = True
    sync_interval: int = 30
    supported_formats: list = ["txt", "pdf", "docx", "csv"]
    chunk_size: int = 1000
    chunk_overlap: int = 200


class VectorDBConfig(BaseModel):
    """向量資料庫配置"""
    type: str = "chromadb"
    collection_name: str = "knowledge_base"
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    distance_metric: str = "cosine"


class AIModelConfig(BaseModel):
    """AI 模型配置"""
    provider: str = "ollama"
    model_name: str = "llama3.1:8b"
    api_base: str = "http://localhost:11434"
    temperature: float = 0.7
    max_tokens: int = 2048
    context_window: int = 4096


class OpenAIAPIConfig(BaseModel):
    """OpenAI API 相容介面配置"""
    enabled: bool = True
    host: str = "0.0.0.0"
    port: int = 8000
    api_key: str = "local-ai-key"


class MCPConfig(BaseModel):
    """MCP 配置"""
    enabled: bool = True
    host: str = "localhost"
    port: int = 8001
    tools: list = []


class WebUIConfig(BaseModel):
    """Web UI 配置"""
    enabled: bool = True
    host: str = "0.0.0.0"
    port: int = 7860
    theme: str = "default"
    language: str = "zh-TW"
    max_history: int = 50


class RAGConfig(BaseModel):
    """RAG 配置"""
    retrieval_k: int = 5
    similarity_threshold: float = 0.7
    rerank: bool = False
    response_language: str = "zh-TW"
    include_source: bool = True


class SecurityConfig(BaseModel):
    """安全配置"""
    cors_origins: list = ["*"]
    rate_limit: int = 100
    max_file_size: str = "50MB"


class Config(BaseModel):
    """主配置類別"""
    system: SystemConfig = SystemConfig()
    knowledge_base: KnowledgeBaseConfig = KnowledgeBaseConfig()
    vector_db: VectorDBConfig = VectorDBConfig()
    ai_model: AIModelConfig = AIModelConfig()
    openai_api: OpenAIAPIConfig = OpenAIAPIConfig()
    mcp: MCPConfig = MCPConfig()
    web_ui: WebUIConfig = WebUIConfig()
    rag: RAGConfig = RAGConfig()
    security: SecurityConfig = SecurityConfig()


class ConfigManager:
    """配置管理器"""
    
    def __init__(self, config_path: Optional[str] = None):
        self.config_path = config_path or "config/config.yaml"
        self.config: Optional[Config] = None
        self._load_config()
    
    def _load_config(self) -> None:
        """載入配置檔案"""
        try:
            config_file = Path(self.config_path)
            if not config_file.exists():
                logger.warning(f"配置檔案不存在: {self.config_path}，使用預設配置")
                self.config = Config()
                self.save_config()
                return
            
            with open(config_file, 'r', encoding='utf-8') as f:
                config_data = yaml.safe_load(f)
            
            self.config = Config(**config_data)
            logger.info(f"成功載入配置檔案: {self.config_path}")
            
        except Exception as e:
            logger.error(f"載入配置檔案失敗: {e}")
            logger.info("使用預設配置")
            self.config = Config()
    
    def save_config(self) -> None:
        """儲存配置檔案"""
        try:
            config_file = Path(self.config_path)
            config_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(config_file, 'w', encoding='utf-8') as f:
                yaml.dump(
                    self.config.model_dump(),
                    f,
                    default_flow_style=False,
                    allow_unicode=True,
                    indent=2
                )
            
            logger.info(f"配置檔案已儲存: {self.config_path}")
            
        except Exception as e:
            logger.error(f"儲存配置檔案失敗: {e}")
    
    def get_config(self) -> Config:
        """取得配置物件"""
        return self.config
    
    def update_config(self, **kwargs) -> None:
        """更新配置"""
        try:
            for key, value in kwargs.items():
                if hasattr(self.config, key):
                    setattr(self.config, key, value)
            
            self.save_config()
            logger.info("配置已更新")
            
        except Exception as e:
            logger.error(f"更新配置失敗: {e}")
    
    def get_absolute_path(self, relative_path: str) -> str:
        """取得絕對路徑"""
        if os.path.isabs(relative_path):
            return relative_path
        
        # 相對於專案根目錄
        project_root = Path(__file__).parent.parent.parent
        return str(project_root / relative_path)


# 全域配置管理器實例
config_manager = ConfigManager()


def get_config() -> Config:
    """取得全域配置"""
    return config_manager.get_config()


def get_config_manager() -> ConfigManager:
    """取得配置管理器"""
    return config_manager

