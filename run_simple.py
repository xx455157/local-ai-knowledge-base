#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
簡化版本地 AI 知識庫
直接執行即可使用
"""

import os
import sys
import time
from pathlib import Path

# 設定 UTF-8 編碼
if os.name == 'nt':  # Windows
    os.environ['PYTHONIOENCODING'] = 'utf-8'
    os.environ['PYTHONUTF8'] = '1'

# 添加 src 目錄到 Python 路徑
sys.path.insert(0, str(Path(__file__).parent / "src"))

def check_dependencies():
    """檢查依賴套件"""
    required_packages = [
        'yaml', 'loguru', 'watchdog', 'pydantic', 
        'fastapi', 'uvicorn', 'gradio', 'requests'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'yaml':
                import yaml
            elif package == 'loguru':
                import loguru
            elif package == 'watchdog':
                import watchdog
            elif package == 'pydantic':
                import pydantic
            elif package == 'fastapi':
                import fastapi
            elif package == 'uvicorn':
                import uvicorn
            elif package == 'gradio':
                import gradio
            elif package == 'requests':
                import requests
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ 缺少以下依賴套件:")
        for pkg in missing_packages:
            print(f"   - {pkg}")
        print("\n請執行以下命令安裝:")
        if os.name == 'nt':  # Windows
            print("pip install pyyaml loguru watchdog pydantic fastapi uvicorn gradio requests")
        else:  # Linux/Mac
            print("pip3 install pyyaml loguru watchdog pydantic fastapi uvicorn gradio requests")
        return False
    
    return True

def create_sample_files():
    """建立範例檔案"""
    try:
        # 建立必要目錄
        os.makedirs("data/documents", exist_ok=True)
        os.makedirs("data/vector_db", exist_ok=True)
        os.makedirs("logs", exist_ok=True)
        
        # 建立範例文件
        sample_file = Path("data/documents/範例文件.txt")
        if not sample_file.exists():
            sample_content = """這是一個測試文件。

本文件包含一些範例內容，用於測試知識庫的功能。

知識庫可以處理中文內容，並支援文件檢索和問答功能。

您可以將更多文件放入 data/documents 資料夾中，系統會自動處理。

支援的檔案格式包括：
- TXT: 純文字檔案
- PDF: PDF 文件
- DOCX: Word 文件  
- CSV: 逗號分隔值檔案

使用方法：
1. 將文件放入 data/documents 資料夾
2. 在網頁介面中輸入問題
3. AI 會根據文件內容回答問題
"""
            sample_file.write_text(sample_content, encoding='utf-8')
            print(f"✅ 已建立範例文件: {sample_file}")
        
        return True
        
    except Exception as e:
        print(f"❌ 建立範例檔案失敗: {e}")
        return False

def main():
    """主函數"""
    print("🤖 本地 AI 知識庫與推理環境")
    print("=" * 50)
    
    # 檢查依賴套件
    print("📦 檢查依賴套件...")
    if not check_dependencies():
        input("\n按 Enter 鍵退出...")
        return
    
    print("✅ 所有依賴套件已安裝")
    
    # 建立範例檔案
    print("📁 準備檔案和目錄...")
    if not create_sample_files():
        input("\n按 Enter 鍵退出...")
        return
    
    # 導入並啟動系統
    try:
        print("🚀 啟動系統...")
        from main import LocalAIKnowledgeBase
        
        # 建立系統實例
        system = LocalAIKnowledgeBase()
        
        print("✅ 系統初始化完成")
        print("🌐 Web 介面將在 http://localhost:7860 啟動")
        print("💡 按 Ctrl+C 可停止系統")
        print("-" * 50)
        
        # 運行系統
        system.run()
        
    except KeyboardInterrupt:
        print("\n👋 系統已停止")
    except Exception as e:
        print(f"\n❌ 系統運行失敗: {e}")
        print("\n請檢查:")
        print("1. Python 版本是否為 3.8+")
        print("2. 所有依賴套件是否已正確安裝")
        print("3. 埠號 7860 是否被其他程式佔用")
    
    if os.name == 'nt':  # Windows
        input("\n按 Enter 鍵退出...")

if __name__ == "__main__":
    main()

