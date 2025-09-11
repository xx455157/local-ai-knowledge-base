"""
檔案監控與同步模組
監控指定資料夾的檔案變化，自動同步到知識庫
"""

import os
import time
import threading
from pathlib import Path
from typing import Callable, List, Optional, Set
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileSystemEvent
from loguru import logger


class DocumentFileHandler(FileSystemEventHandler):
    """文件檔案處理器"""
    
    def __init__(
        self,
        supported_formats: List[str],
        on_file_changed: Callable[[str, str], None],
        debounce_seconds: float = 2.0
    ):
        super().__init__()
        self.supported_formats = [f.lower() for f in supported_formats]
        self.on_file_changed = on_file_changed
        self.debounce_seconds = debounce_seconds
        self._pending_files: Set[str] = set()
        self._timer: Optional[threading.Timer] = None
        self._lock = threading.Lock()
    
    def _is_supported_file(self, file_path: str) -> bool:
        """檢查是否為支援的檔案格式"""
        return Path(file_path).suffix.lower().lstrip('.') in self.supported_formats
    
    def _process_pending_files(self):
        """處理待處理的檔案"""
        with self._lock:
            if not self._pending_files:
                return
            
            files_to_process = self._pending_files.copy()
            self._pending_files.clear()
            self._timer = None
        
        for file_path in files_to_process:
            try:
                if os.path.exists(file_path) and os.path.isfile(file_path):
                    logger.info(f"處理檔案變更: {file_path}")
                    self.on_file_changed(file_path, "modified")
                else:
                    logger.info(f"處理檔案刪除: {file_path}")
                    self.on_file_changed(file_path, "deleted")
            except Exception as e:
                logger.error(f"處理檔案 {file_path} 時發生錯誤: {e}")
    
    def _schedule_processing(self):
        """排程檔案處理"""
        with self._lock:
            if self._timer:
                self._timer.cancel()
            
            self._timer = threading.Timer(
                self.debounce_seconds,
                self._process_pending_files
            )
            self._timer.start()
    
    def on_created(self, event: FileSystemEvent):
        """檔案建立事件"""
        if not event.is_directory and self._is_supported_file(event.src_path):
            with self._lock:
                self._pending_files.add(event.src_path)
            self._schedule_processing()
    
    def on_modified(self, event: FileSystemEvent):
        """檔案修改事件"""
        if not event.is_directory and self._is_supported_file(event.src_path):
            with self._lock:
                self._pending_files.add(event.src_path)
            self._schedule_processing()
    
    def on_deleted(self, event: FileSystemEvent):
        """檔案刪除事件"""
        if not event.is_directory and self._is_supported_file(event.src_path):
            with self._lock:
                self._pending_files.add(event.src_path)
            self._schedule_processing()
    
    def on_moved(self, event: FileSystemEvent):
        """檔案移動事件"""
        if not event.is_directory:
            # 處理舊檔案刪除
            if self._is_supported_file(event.src_path):
                with self._lock:
                    self._pending_files.add(event.src_path)
            
            # 處理新檔案建立
            if hasattr(event, 'dest_path') and self._is_supported_file(event.dest_path):
                with self._lock:
                    self._pending_files.add(event.dest_path)
            
            self._schedule_processing()


class FileMonitor:
    """檔案監控器"""
    
    def __init__(
        self,
        watch_directory: str,
        supported_formats: List[str],
        on_file_changed: Callable[[str, str], None],
        debounce_seconds: float = 2.0
    ):
        self.watch_directory = Path(watch_directory)
        self.supported_formats = supported_formats
        self.on_file_changed = on_file_changed
        self.debounce_seconds = debounce_seconds
        
        self.observer: Optional[Observer] = None
        self.event_handler: Optional[DocumentFileHandler] = None
        self._running = False
    
    def start(self) -> None:
        """啟動檔案監控"""
        if self._running:
            logger.warning("檔案監控已在執行中")
            return
        
        try:
            # 確保監控目錄存在
            self.watch_directory.mkdir(parents=True, exist_ok=True)
            
            # 建立事件處理器
            self.event_handler = DocumentFileHandler(
                self.supported_formats,
                self.on_file_changed,
                self.debounce_seconds
            )
            
            # 建立觀察器
            self.observer = Observer()
            self.observer.schedule(
                self.event_handler,
                str(self.watch_directory),
                recursive=True
            )
            
            # 啟動觀察器
            self.observer.start()
            self._running = True
            
            logger.info(f"檔案監控已啟動，監控目錄: {self.watch_directory}")
            
        except Exception as e:
            logger.error(f"啟動檔案監控失敗: {e}")
            self.stop()
    
    def stop(self) -> None:
        """停止檔案監控"""
        if not self._running:
            return
        
        try:
            if self.observer:
                self.observer.stop()
                self.observer.join(timeout=5)
                self.observer = None
            
            self.event_handler = None
            self._running = False
            
            logger.info("檔案監控已停止")
            
        except Exception as e:
            logger.error(f"停止檔案監控時發生錯誤: {e}")
    
    def is_running(self) -> bool:
        """檢查監控是否在執行"""
        return self._running
    
    def scan_existing_files(self) -> List[str]:
        """掃描現有檔案"""
        existing_files = []
        
        try:
            for file_path in self.watch_directory.rglob("*"):
                if (file_path.is_file() and 
                    file_path.suffix.lower().lstrip('.') in 
                    [f.lower() for f in self.supported_formats]):
                    existing_files.append(str(file_path))
            
            logger.info(f"掃描到 {len(existing_files)} 個現有檔案")
            
        except Exception as e:
            logger.error(f"掃描現有檔案時發生錯誤: {e}")
        
        return existing_files


class FileSync:
    """檔案同步管理器"""
    
    def __init__(
        self,
        documents_dir: str,
        supported_formats: List[str],
        sync_callback: Callable[[str, str], None],
        auto_sync: bool = True,
        sync_interval: int = 30
    ):
        self.documents_dir = documents_dir
        self.supported_formats = supported_formats
        self.sync_callback = sync_callback
        self.auto_sync = auto_sync
        self.sync_interval = sync_interval
        
        self.file_monitor: Optional[FileMonitor] = None
        self._sync_thread: Optional[threading.Thread] = None
        self._stop_sync = threading.Event()
    
    def start(self) -> None:
        """啟動檔案同步"""
        try:
            # 啟動檔案監控
            if self.auto_sync:
                self.file_monitor = FileMonitor(
                    self.documents_dir,
                    self.supported_formats,
                    self._handle_file_change
                )
                self.file_monitor.start()
                
                # 掃描現有檔案
                existing_files = self.file_monitor.scan_existing_files()
                for file_path in existing_files:
                    self._handle_file_change(file_path, "existing")
            
            logger.info("檔案同步已啟動")
            
        except Exception as e:
            logger.error(f"啟動檔案同步失敗: {e}")
    
    def stop(self) -> None:
        """停止檔案同步"""
        try:
            # 停止檔案監控
            if self.file_monitor:
                self.file_monitor.stop()
                self.file_monitor = None
            
            # 停止同步執行緒
            self._stop_sync.set()
            if self._sync_thread and self._sync_thread.is_alive():
                self._sync_thread.join(timeout=5)
            
            logger.info("檔案同步已停止")
            
        except Exception as e:
            logger.error(f"停止檔案同步時發生錯誤: {e}")
    
    def _handle_file_change(self, file_path: str, event_type: str) -> None:
        """處理檔案變更"""
        try:
            logger.info(f"檔案變更事件: {event_type} - {file_path}")
            self.sync_callback(file_path, event_type)
            
        except Exception as e:
            logger.error(f"處理檔案變更時發生錯誤: {e}")
    
    def manual_sync(self) -> None:
        """手動同步"""
        try:
            if not self.file_monitor:
                self.file_monitor = FileMonitor(
                    self.documents_dir,
                    self.supported_formats,
                    self._handle_file_change
                )
            
            existing_files = self.file_monitor.scan_existing_files()
            for file_path in existing_files:
                self._handle_file_change(file_path, "manual_sync")
            
            logger.info("手動同步完成")
            
        except Exception as e:
            logger.error(f"手動同步失敗: {e}")
    
    def is_running(self) -> bool:
        """檢查同步是否在執行"""
        return self.file_monitor and self.file_monitor.is_running()

