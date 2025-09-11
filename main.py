#!/usr/bin/env python3
"""
本地 AI 知識庫與推理環境
主程式入口點
"""

import os
import sys
import time
import threading
from pathlib import Path

# 添加 src 目錄到 Python 路徑
sys.path.insert(0, str(Path(__file__).parent / "src"))

from core.config import get_config, get_config_manager
from core.logger import setup_logger, get_logger
from core.file_monitor import FileSync
from knowledge.document_parser import DocumentParser
from knowledge.vector_store import KnowledgeBase

import gradio as gr


class LocalAIKnowledgeBase:
    """本地 AI 知識庫主類別"""
    
    def __init__(self):
        self.config = None
        self.logger = None
        self.knowledge_base = None
        self.file_sync = None
        self.gradio_app = None
        self._running = False
        
        # 初始化系統
        self._initialize()
    
    def _initialize(self):
        """初始化系統"""
        try:
            # 載入配置
            self.config = get_config()
            
            # 設定日誌
            setup_logger(
                log_level=self.config.system.log_level,
                log_file="logs/system.log",
                debug=self.config.system.debug
            )
            self.logger = get_logger("main")
            
            self.logger.info("=== 本地 AI 知識庫系統啟動 ===")
            self.logger.info(f"系統版本: {self.config.system.version}")
            
            # 初始化知識庫
            self.knowledge_base = KnowledgeBase(self.config)
            
            # 初始化檔案同步
            self._setup_file_sync()
            
            self.logger.info("系統初始化完成")
            
        except Exception as e:
            print(f"系統初始化失敗: {e}")
            sys.exit(1)
    
    def _setup_file_sync(self):
        """設定檔案同步"""
        try:
            def on_file_changed(file_path: str, event_type: str):
                """檔案變更回調"""
                try:
                    if event_type == "deleted":
                        self.knowledge_base.remove_document(file_path)
                    else:
                        # 檢查檔案格式
                        if self.knowledge_base.document_parser.is_supported_format(file_path):
                            self.knowledge_base.ingest_document(file_path)
                        else:
                            self.logger.debug(f"跳過不支援的檔案格式: {file_path}")
                            
                except Exception as e:
                    self.logger.error(f"處理檔案變更失敗: {e}")
            
            self.file_sync = FileSync(
                documents_dir=self.config.knowledge_base.documents_dir,
                supported_formats=self.config.knowledge_base.supported_formats,
                sync_callback=on_file_changed,
                auto_sync=self.config.knowledge_base.auto_sync,
                sync_interval=self.config.knowledge_base.sync_interval
            )
            
        except Exception as e:
            self.logger.error(f"設定檔案同步失敗: {e}")
            raise
    
    def start_services(self):
        """啟動所有服務"""
        try:
            self.logger.info("啟動服務...")
            
            # 啟動檔案同步
            if self.config.knowledge_base.auto_sync:
                self.file_sync.start()
                self.logger.info("檔案同步服務已啟動")
            
            # 建立 Gradio 介面
            self._create_gradio_interface()
            
            self._running = True
            self.logger.info("所有服務已啟動")
            
        except Exception as e:
            self.logger.error(f"啟動服務失敗: {e}")
            raise
    
    def stop_services(self):
        """停止所有服務"""
        try:
            self.logger.info("停止服務...")
            
            self._running = False
            
            # 停止檔案同步
            if self.file_sync:
                self.file_sync.stop()
                self.logger.info("檔案同步服務已停止")
            
            self.logger.info("所有服務已停止")
            
        except Exception as e:
            self.logger.error(f"停止服務失敗: {e}")
    
    def _create_gradio_interface(self):
        """建立 Gradio Web 介面"""
        try:
            # 問答功能
            def chat_with_knowledge_base(message, history):
                """與知識庫對話"""
                try:
                    if not message.strip():
                        return history, ""
                    
                    # 搜尋相關文件
                    search_results = self.knowledge_base.search(
                        message, 
                        k=self.config.rag.retrieval_k,
                        threshold=self.config.rag.similarity_threshold
                    )
                    
                    # 建立回應
                    if search_results:
                        response_parts = ["根據您的知識庫，我找到以下相關資訊：\n"]
                        
                        for i, result in enumerate(search_results, 1):
                            content = result['content'][:500]  # 限制長度
                            similarity = result['similarity']
                            file_name = Path(result['metadata'].get('file_path', '')).name
                            
                            response_parts.append(f"**{i}. 來源：{file_name}** (相似度: {similarity:.2f})")
                            response_parts.append(f"{content}...\n")
                        
                        response = "\n".join(response_parts)
                    else:
                        response = "抱歉，我在您的知識庫中沒有找到相關資訊。請確認：\n1. 已上傳相關文件到 data/documents 資料夾\n2. 文件格式為支援的格式（txt, pdf, docx, csv）\n3. 嘗試使用不同的關鍵字搜尋"
                    
                    # 更新對話歷史
                    history.append([message, response])
                    
                    return history, ""
                    
                except Exception as e:
                    error_msg = f"處理訊息時發生錯誤: {str(e)}"
                    self.logger.error(error_msg)
                    history.append([message, error_msg])
                    return history, ""
            
            # 檔案上傳功能
            def upload_file(file):
                """上傳檔案"""
                try:
                    if file is None:
                        return "請選擇要上傳的檔案"
                    
                    # 檢查檔案格式
                    if not self.knowledge_base.document_parser.is_supported_format(file.name):
                        return f"不支援的檔案格式。支援的格式：{', '.join(self.config.knowledge_base.supported_formats)}"
                    
                    # 複製檔案到文件目錄
                    documents_dir = Path(self.config.knowledge_base.documents_dir)
                    documents_dir.mkdir(parents=True, exist_ok=True)
                    
                    target_path = documents_dir / Path(file.name).name
                    
                    # 讀取並寫入檔案
                    with open(file.name, 'rb') as src, open(target_path, 'wb') as dst:
                        dst.write(src.read())
                    
                    # 手動觸發文件處理
                    success = self.knowledge_base.ingest_document(str(target_path))
                    
                    if success:
                        return f"檔案 {Path(file.name).name} 上傳並處理成功！"
                    else:
                        return f"檔案上傳成功，但處理時發生錯誤"
                        
                except Exception as e:
                    error_msg = f"上傳檔案失敗: {str(e)}"
                    self.logger.error(error_msg)
                    return error_msg
            
            # 系統狀態功能
            def get_system_status():
                """取得系統狀態"""
                try:
                    stats = self.knowledge_base.get_stats()
                    
                    status_info = f"""
**系統狀態**
- 運行狀態: {'運行中' if self._running else '已停止'}
- 檔案同步: {'啟用' if self.config.knowledge_base.auto_sync else '停用'}
- 知識庫文件數: {stats['document_count']}
- 支援格式: {', '.join(self.config.knowledge_base.supported_formats)}
- 文件目錄: {self.config.knowledge_base.documents_dir}

**配置資訊**
- 系統版本: {self.config.system.version}
- 向量資料庫: {self.config.vector_db.type}
- 文本切分大小: {self.config.knowledge_base.chunk_size}
- 檢索數量: {self.config.rag.retrieval_k}
"""
                    return status_info
                    
                except Exception as e:
                    return f"取得系統狀態失敗: {str(e)}"
            
            # 手動同步功能
            def manual_sync():
                """手動同步文件"""
                try:
                    self.file_sync.manual_sync()
                    stats = self.knowledge_base.get_stats()
                    return f"手動同步完成！目前知識庫共有 {stats['document_count']} 個文件。"
                    
                except Exception as e:
                    return f"手動同步失敗: {str(e)}"
            
            # 建立 Gradio 介面
            with gr.Blocks(title="本地 AI 知識庫", theme=gr.themes.Soft()) as self.gradio_app:
                gr.Markdown("# 🤖 本地 AI 知識庫與推理環境")
                gr.Markdown("上傳文件到知識庫，然後與 AI 對話來查詢相關資訊。")
                
                with gr.Tab("💬 智能問答"):
                    chatbot = gr.Chatbot(
                        label="對話記錄",
                        height=400,
                        show_label=True
                    )
                    
                    with gr.Row():
                        msg = gr.Textbox(
                            label="輸入您的問題",
                            placeholder="請輸入您想查詢的問題...",
                            scale=4
                        )
                        send_btn = gr.Button("發送", scale=1, variant="primary")
                    
                    # 綁定事件
                    msg.submit(chat_with_knowledge_base, [msg, chatbot], [chatbot, msg])
                    send_btn.click(chat_with_knowledge_base, [msg, chatbot], [chatbot, msg])
                
                with gr.Tab("📁 文件管理"):
                    gr.Markdown("### 上傳文件到知識庫")
                    
                    file_upload = gr.File(
                        label="選擇文件",
                        file_types=[".txt", ".pdf", ".docx", ".csv"]
                    )
                    upload_btn = gr.Button("上傳文件", variant="primary")
                    upload_result = gr.Textbox(label="上傳結果", interactive=False)
                    
                    upload_btn.click(upload_file, inputs=file_upload, outputs=upload_result)
                    
                    gr.Markdown("### 手動同步")
                    sync_btn = gr.Button("同步文件目錄", variant="secondary")
                    sync_result = gr.Textbox(label="同步結果", interactive=False)
                    
                    sync_btn.click(manual_sync, outputs=sync_result)
                
                with gr.Tab("⚙️ 系統狀態"):
                    status_btn = gr.Button("刷新狀態", variant="secondary")
                    status_display = gr.Markdown(label="系統狀態")
                    
                    status_btn.click(get_system_status, outputs=status_display)
                    
                    # 初始載入狀態
                    self.gradio_app.load(get_system_status, outputs=status_display)
            
            self.logger.info("Gradio 介面建立完成")
            
        except Exception as e:
            self.logger.error(f"建立 Gradio 介面失敗: {e}")
            raise
    
    def run(self):
        """運行系統"""
        try:
            # 啟動服務
            self.start_services()
            
            # 啟動 Web 介面
            self.logger.info(f"啟動 Web 介面，地址: http://{self.config.web_ui.host}:{self.config.web_ui.port}")
            
            self.gradio_app.launch(
                server_name=self.config.web_ui.host,
                server_port=self.config.web_ui.port,
                share=False,
                show_error=True,
                quiet=False
            )
            
        except KeyboardInterrupt:
            self.logger.info("收到中斷信號，正在關閉系統...")
        except Exception as e:
            self.logger.error(f"運行系統時發生錯誤: {e}")
        finally:
            self.stop_services()


def main():
    """主函數"""
    try:
        # 建立系統實例
        system = LocalAIKnowledgeBase()
        
        # 運行系統
        system.run()
        
    except Exception as e:
        print(f"系統啟動失敗: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

