"""
日誌系統模組
統一管理系統日誌
"""

import sys
from pathlib import Path
from loguru import logger
from typing import Optional


class LoggerManager:
    """日誌管理器"""
    
    def __init__(self):
        self._initialized = False
    
    def setup_logger(
        self,
        log_level: str = "INFO",
        log_file: Optional[str] = None,
        debug: bool = False
    ) -> None:
        """設定日誌系統"""
        if self._initialized:
            return
        
        # 移除預設處理器
        logger.remove()
        
        # 設定日誌格式
        log_format = (
            "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
            "<level>{message}</level>"
        )
        
        # 控制台輸出
        logger.add(
            sys.stdout,
            format=log_format,
            level=log_level,
            colorize=True,
            backtrace=debug,
            diagnose=debug
        )
        
        # 檔案輸出
        if log_file:
            log_path = Path(log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)
            
            logger.add(
                log_file,
                format=log_format,
                level=log_level,
                rotation="10 MB",
                retention="7 days",
                compression="zip",
                backtrace=debug,
                diagnose=debug,
                encoding="utf-8"
            )
        
        self._initialized = True
        logger.info("日誌系統初始化完成")
    
    def get_logger(self, name: Optional[str] = None):
        """取得日誌記錄器"""
        if name:
            return logger.bind(name=name)
        return logger


# 全域日誌管理器
logger_manager = LoggerManager()


def setup_logger(log_level: str = "INFO", log_file: Optional[str] = None, debug: bool = False):
    """設定日誌系統"""
    logger_manager.setup_logger(log_level, log_file, debug)


def get_logger(name: Optional[str] = None):
    """取得日誌記錄器"""
    return logger_manager.get_logger(name)

