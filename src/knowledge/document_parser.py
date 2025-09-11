"""
文件解析器模組
支援 txt、pdf、docx、csv 檔案解析
"""

import os
import csv
from pathlib import Path
from typing import List, Dict, Any, Optional
from loguru import logger


class DocumentParser:
    """文件解析器"""
    
    def __init__(self):
        self.supported_formats = ['txt', 'pdf', 'docx', 'csv']
    
    def parse_document(self, file_path: str) -> Dict[str, Any]:
        """解析文件"""
        try:
            file_path = Path(file_path)
            
            if not file_path.exists():
                raise FileNotFoundError(f"檔案不存在: {file_path}")
            
            file_extension = file_path.suffix.lower().lstrip('.')
            
            if file_extension not in self.supported_formats:
                raise ValueError(f"不支援的檔案格式: {file_extension}")
            
            # 根據檔案類型選擇解析方法
            if file_extension == 'txt':
                content = self._parse_txt(file_path)
            elif file_extension == 'pdf':
                content = self._parse_pdf(file_path)
            elif file_extension == 'docx':
                content = self._parse_docx(file_path)
            elif file_extension == 'csv':
                content = self._parse_csv(file_path)
            else:
                raise ValueError(f"未實作的檔案格式: {file_extension}")
            
            return {
                'file_path': str(file_path),
                'file_name': file_path.name,
                'file_type': file_extension,
                'content': content,
                'size': file_path.stat().st_size,
                'modified_time': file_path.stat().st_mtime
            }
            
        except Exception as e:
            logger.error(f"解析文件失敗 {file_path}: {e}")
            raise
    
    def _parse_txt(self, file_path: Path) -> str:
        """解析 TXT 檔案"""
        try:
            # 嘗試不同編碼
            encodings = ['utf-8', 'utf-8-sig', 'big5', 'gbk', 'cp1252']
            
            for encoding in encodings:
                try:
                    with open(file_path, 'r', encoding=encoding) as f:
                        content = f.read()
                    logger.debug(f"成功使用 {encoding} 編碼讀取 {file_path}")
                    return content
                except UnicodeDecodeError:
                    continue
            
            # 如果所有編碼都失敗，使用二進位模式並忽略錯誤
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            logger.warning(f"使用 utf-8 編碼並忽略錯誤讀取 {file_path}")
            return content
            
        except Exception as e:
            logger.error(f"解析 TXT 檔案失敗 {file_path}: {e}")
            raise
    
    def _parse_pdf(self, file_path: Path) -> str:
        """解析 PDF 檔案（簡化版）"""
        try:
            # 這裡使用簡化的 PDF 解析
            # 在實際使用中，您需要安裝 pypdf2 或 pdfplumber
            logger.warning(f"PDF 解析功能尚未完全實作，返回檔案路徑: {file_path}")
            return f"PDF 檔案: {file_path.name}\n內容需要安裝 PDF 解析套件才能提取。"
            
        except Exception as e:
            logger.error(f"解析 PDF 檔案失敗 {file_path}: {e}")
            raise
    
    def _parse_docx(self, file_path: Path) -> str:
        """解析 DOCX 檔案（簡化版）"""
        try:
            # 這裡使用簡化的 DOCX 解析
            # 在實際使用中，您需要安裝 python-docx
            logger.warning(f"DOCX 解析功能尚未完全實作，返回檔案路徑: {file_path}")
            return f"DOCX 檔案: {file_path.name}\n內容需要安裝 DOCX 解析套件才能提取。"
            
        except Exception as e:
            logger.error(f"解析 DOCX 檔案失敗 {file_path}: {e}")
            raise
    
    def _parse_csv(self, file_path: Path) -> str:
        """解析 CSV 檔案"""
        try:
            content_lines = []
            
            # 嘗試不同編碼
            encodings = ['utf-8', 'utf-8-sig', 'big5', 'gbk', 'cp1252']
            
            for encoding in encodings:
                try:
                    with open(file_path, 'r', encoding=encoding, newline='') as f:
                        # 自動偵測分隔符
                        sample = f.read(1024)
                        f.seek(0)
                        
                        sniffer = csv.Sniffer()
                        delimiter = sniffer.sniff(sample).delimiter
                        
                        reader = csv.reader(f, delimiter=delimiter)
                        rows = list(reader)
                    
                    logger.debug(f"成功使用 {encoding} 編碼讀取 CSV {file_path}")
                    break
                    
                except UnicodeDecodeError:
                    continue
            else:
                # 如果所有編碼都失敗
                with open(file_path, 'r', encoding='utf-8', errors='ignore', newline='') as f:
                    reader = csv.reader(f)
                    rows = list(reader)
                logger.warning(f"使用 utf-8 編碼並忽略錯誤讀取 CSV {file_path}")
            
            # 轉換為文字格式
            if rows:
                # 假設第一行是標題
                headers = rows[0] if rows else []
                content_lines.append(f"CSV 檔案: {file_path.name}")
                content_lines.append(f"欄位數: {len(headers)}")
                content_lines.append(f"資料行數: {len(rows) - 1}")
                content_lines.append("")
                
                if headers:
                    content_lines.append("欄位名稱:")
                    for i, header in enumerate(headers, 1):
                        content_lines.append(f"{i}. {header}")
                    content_lines.append("")
                
                # 顯示前幾行資料
                max_preview_rows = min(5, len(rows))
                if max_preview_rows > 1:
                    content_lines.append("資料預覽:")
                    for i in range(1, max_preview_rows):
                        row_data = " | ".join(str(cell) for cell in rows[i])
                        content_lines.append(f"第{i}行: {row_data}")
            
            return "\n".join(content_lines)
            
        except Exception as e:
            logger.error(f"解析 CSV 檔案失敗 {file_path}: {e}")
            raise
    
    def is_supported_format(self, file_path: str) -> bool:
        """檢查是否為支援的檔案格式"""
        file_extension = Path(file_path).suffix.lower().lstrip('.')
        return file_extension in self.supported_formats
    
    def get_supported_formats(self) -> List[str]:
        """取得支援的檔案格式"""
        return self.supported_formats.copy()


class TextSplitter:
    """文本切分器"""
    
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    
    def split_text(self, text: str, metadata: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """切分文本"""
        try:
            if not text or not text.strip():
                return []
            
            chunks = []
            text = text.strip()
            
            # 如果文本長度小於 chunk_size，直接返回
            if len(text) <= self.chunk_size:
                chunk_data = {
                    'content': text,
                    'metadata': metadata or {},
                    'chunk_index': 0,
                    'start_pos': 0,
                    'end_pos': len(text)
                }
                return [chunk_data]
            
            # 切分文本
            start = 0
            chunk_index = 0
            
            while start < len(text):
                # 計算結束位置
                end = start + self.chunk_size
                
                # 如果不是最後一個 chunk，嘗試在句號、換行符等處切分
                if end < len(text):
                    # 尋找最佳切分點
                    best_split = self._find_best_split_point(text, start, end)
                    if best_split > start:
                        end = best_split
                
                # 提取 chunk
                chunk_text = text[start:end].strip()
                
                if chunk_text:
                    chunk_data = {
                        'content': chunk_text,
                        'metadata': metadata or {},
                        'chunk_index': chunk_index,
                        'start_pos': start,
                        'end_pos': end
                    }
                    chunks.append(chunk_data)
                    chunk_index += 1
                
                # 計算下一個 chunk 的起始位置
                if end >= len(text):
                    break
                
                start = max(start + 1, end - self.chunk_overlap)
            
            logger.debug(f"文本切分完成，共 {len(chunks)} 個 chunks")
            return chunks
            
        except Exception as e:
            logger.error(f"文本切分失敗: {e}")
            raise
    
    def _find_best_split_point(self, text: str, start: int, end: int) -> int:
        """尋找最佳切分點"""
        # 優先順序：句號 > 換行符 > 空格
        search_range = min(100, (end - start) // 4)  # 在後 1/4 範圍內搜尋
        search_start = max(start, end - search_range)
        
        # 尋找句號
        for i in range(end - 1, search_start - 1, -1):
            if text[i] in '。！？.!?':
                return i + 1
        
        # 尋找換行符
        for i in range(end - 1, search_start - 1, -1):
            if text[i] == '\n':
                return i + 1
        
        # 尋找空格
        for i in range(end - 1, search_start - 1, -1):
            if text[i] == ' ':
                return i + 1
        
        # 如果找不到合適的切分點，返回原始結束位置
        return end

