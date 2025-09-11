#!/usr/bin/env python3
"""
核心模組測試
測試配置管理、日誌系統和檔案監控功能
"""

import os
import sys
import time
from pathlib import Path

# 添加 src 目錄到 Python 路徑
sys.path.insert(0, str(Path(__file__).parent / "src"))

from core.config import ConfigManager, get_config
from core.logger import setup_logger, get_logger
from core.file_monitor import FileSync


def test_config_manager():
    """測試配置管理器"""
    print("=== 測試配置管理器 ===")
    
    # 測試載入配置
    config_manager = ConfigManager("config/config.yaml")
    config = config_manager.get_config()
    
    print(f"系統名稱: {config.system.name}")
    print(f"版本: {config.system.version}")
    print(f"知識庫名稱: {config.knowledge_base.name}")
    print(f"向量資料庫類型: {config.vector_db.type}")
    print(f"AI 模型提供者: {config.ai_model.provider}")
    print(f"Web UI 埠號: {config.web_ui.port}")
    
    print("✅ 配置管理器測試通過")
    return True


def test_logger():
    """測試日誌系統"""
    print("\n=== 測試日誌系統 ===")
    
    # 設定日誌
    setup_logger(
        log_level="INFO",
        log_file="logs/test.log",
        debug=True
    )
    
    logger = get_logger("test")
    
    logger.info("這是一條資訊日誌")
    logger.warning("這是一條警告日誌")
    logger.error("這是一條錯誤日誌")
    
    print("✅ 日誌系統測試通過")
    return True


def test_file_monitor():
    """測試檔案監控"""
    print("\n=== 測試檔案監控 ===")
    
    # 建立測試目錄
    test_dir = Path("data/test_documents")
    test_dir.mkdir(parents=True, exist_ok=True)
    
    # 檔案變更回調函數
    def on_file_changed(file_path: str, event_type: str):
        print(f"檔案變更: {event_type} - {file_path}")
    
    # 建立檔案同步器
    file_sync = FileSync(
        documents_dir=str(test_dir),
        supported_formats=["txt", "pdf", "docx"],
        sync_callback=on_file_changed,
        auto_sync=True
    )
    
    try:
        # 啟動檔案同步
        file_sync.start()
        
        # 建立測試檔案
        test_file = test_dir / "test.txt"
        test_file.write_text("這是一個測試檔案", encoding="utf-8")
        
        # 等待檔案監控處理
        time.sleep(3)
        
        # 修改檔案
        test_file.write_text("這是修改後的測試檔案", encoding="utf-8")
        
        # 等待檔案監控處理
        time.sleep(3)
        
        # 刪除檔案
        test_file.unlink()
        
        # 等待檔案監控處理
        time.sleep(3)
        
        print("✅ 檔案監控測試通過")
        return True
        
    finally:
        file_sync.stop()


def main():
    """主測試函數"""
    print("開始核心模組測試...\n")
    
    try:
        # 測試配置管理器
        if not test_config_manager():
            return False
        
        # 測試日誌系統
        if not test_logger():
            return False
        
        # 測試檔案監控
        if not test_file_monitor():
            return False
        
        print("\n🎉 所有核心模組測試通過！")
        return True
        
    except Exception as e:
        print(f"\n❌ 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

