"""
向量資料庫模組
使用簡化的向量存儲實作，支援基本的檢索功能
"""

import os
import json
import pickle
import hashlib
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
from loguru import logger


class SimpleEmbedding:
    """簡化的嵌入模型"""
    
    def __init__(self):
        self.model_name = "simple_tfidf"
        self.vocabulary = {}
        self.idf_scores = {}
    
    def encode(self, texts: List[str]) -> List[List[float]]:
        """將文本轉換為向量"""
        try:
            if not texts:
                return []
            
            # 建立詞彙表
            self._build_vocabulary(texts)
            
            # 計算 TF-IDF 向量
            vectors = []
            for text in texts:
                vector = self._text_to_tfidf_vector(text)
                vectors.append(vector)
            
            return vectors
            
        except Exception as e:
            logger.error(f"文本編碼失敗: {e}")
            raise
    
    def _build_vocabulary(self, texts: List[str]) -> None:
        """建立詞彙表"""
        try:
            # 簡化的分詞（按空格和標點符號分割）
            all_words = set()
            doc_word_counts = []
            
            for text in texts:
                words = self._simple_tokenize(text.lower())
                doc_words = set(words)
                doc_word_counts.append(doc_words)
                all_words.update(doc_words)
            
            # 建立詞彙表索引
            self.vocabulary = {word: idx for idx, word in enumerate(sorted(all_words))}
            
            # 計算 IDF 分數
            total_docs = len(texts)
            for word in all_words:
                doc_freq = sum(1 for doc_words in doc_word_counts if word in doc_words)
                idf = math.log(total_docs / (doc_freq + 1))
                self.idf_scores[word] = idf
                
        except Exception as e:
            logger.error(f"建立詞彙表失敗: {e}")
            raise
    
    def _simple_tokenize(self, text: str) -> List[str]:
        """簡化的分詞"""
        import re
        # 移除標點符號並分割
        text = re.sub(r'[^\w\s]', ' ', text)
        words = text.split()
        return [word for word in words if len(word) > 1]
    
    def _text_to_tfidf_vector(self, text: str) -> List[float]:
        """將文本轉換為 TF-IDF 向量"""
        try:
            words = self._simple_tokenize(text.lower())
            word_counts = {}
            
            # 計算詞頻
            for word in words:
                word_counts[word] = word_counts.get(word, 0) + 1
            
            # 建立向量
            vector = [0.0] * len(self.vocabulary)
            total_words = len(words)
            
            for word, count in word_counts.items():
                if word in self.vocabulary:
                    tf = count / total_words
                    idf = self.idf_scores.get(word, 0)
                    tfidf = tf * idf
                    vector[self.vocabulary[word]] = tfidf
            
            return vector
            
        except Exception as e:
            logger.error(f"TF-IDF 向量計算失敗: {e}")
            return [0.0] * len(self.vocabulary)


# 添加 math 模組導入
import math


class SimpleVectorStore:
    """簡化的向量資料庫"""
    
    def __init__(self, collection_name: str = "default", persist_directory: str = "./data/vector_db"):
        self.collection_name = collection_name
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        
        self.embedding_model = SimpleEmbedding()
        self.documents = []
        self.vectors = []
        self.metadata = []
        
        # 載入現有資料
        self._load_data()
    
    def add_documents(self, documents: List[Dict[str, Any]]) -> None:
        """添加文件到向量資料庫"""
        try:
            if not documents:
                return
            
            logger.info(f"添加 {len(documents)} 個文件到向量資料庫")
            
            # 提取文本內容
            texts = [doc.get('content', '') for doc in documents]
            
            # 生成向量
            vectors = self.embedding_model.encode(texts)
            
            # 添加到存儲
            for i, doc in enumerate(documents):
                doc_id = self._generate_doc_id(doc)
                
                # 檢查是否已存在
                existing_idx = self._find_document_index(doc_id)
                if existing_idx is not None:
                    # 更新現有文件
                    self.documents[existing_idx] = doc
                    self.vectors[existing_idx] = vectors[i]
                    self.metadata[existing_idx] = {
                        'doc_id': doc_id,
                        'file_path': doc.get('file_path', ''),
                        'chunk_index': doc.get('chunk_index', 0),
                        'timestamp': doc.get('timestamp', 0)
                    }
                else:
                    # 添加新文件
                    self.documents.append(doc)
                    self.vectors.append(vectors[i])
                    self.metadata.append({
                        'doc_id': doc_id,
                        'file_path': doc.get('file_path', ''),
                        'chunk_index': doc.get('chunk_index', 0),
                        'timestamp': doc.get('timestamp', 0)
                    })
            
            # 持久化資料
            self._save_data()
            
            logger.info(f"成功添加文件，目前共有 {len(self.documents)} 個文件")
            
        except Exception as e:
            logger.error(f"添加文件到向量資料庫失敗: {e}")
            raise
    
    def similarity_search(self, query: str, k: int = 5, threshold: float = 0.0) -> List[Dict[str, Any]]:
        """相似度搜尋"""
        try:
            if not self.documents:
                logger.warning("向量資料庫為空")
                return []
            
            # 將查詢轉換為向量
            query_vector = self.embedding_model.encode([query])[0]
            
            # 計算相似度
            similarities = []
            for i, doc_vector in enumerate(self.vectors):
                similarity = self._cosine_similarity(query_vector, doc_vector)
                if similarity >= threshold:
                    similarities.append((i, similarity))
            
            # 按相似度排序
            similarities.sort(key=lambda x: x[1], reverse=True)
            
            # 返回前 k 個結果
            results = []
            for i, (doc_idx, similarity) in enumerate(similarities[:k]):
                result = {
                    'content': self.documents[doc_idx].get('content', ''),
                    'metadata': self.metadata[doc_idx].copy(),
                    'similarity': similarity,
                    'rank': i + 1
                }
                results.append(result)
            
            logger.info(f"搜尋完成，返回 {len(results)} 個結果")
            return results
            
        except Exception as e:
            logger.error(f"相似度搜尋失敗: {e}")
            return []
    
    def delete_documents(self, file_path: str) -> None:
        """刪除指定檔案的所有文件"""
        try:
            indices_to_remove = []
            
            for i, meta in enumerate(self.metadata):
                if meta.get('file_path') == file_path:
                    indices_to_remove.append(i)
            
            # 從後往前刪除，避免索引變化
            for i in reversed(indices_to_remove):
                del self.documents[i]
                del self.vectors[i]
                del self.metadata[i]
            
            if indices_to_remove:
                self._save_data()
                logger.info(f"已刪除檔案 {file_path} 的 {len(indices_to_remove)} 個文件")
            
        except Exception as e:
            logger.error(f"刪除文件失敗: {e}")
            raise
    
    def get_collection_info(self) -> Dict[str, Any]:
        """取得集合資訊"""
        return {
            'collection_name': self.collection_name,
            'document_count': len(self.documents),
            'persist_directory': str(self.persist_directory)
        }
    
    def _generate_doc_id(self, doc: Dict[str, Any]) -> str:
        """生成文件 ID"""
        content = doc.get('content', '')
        file_path = doc.get('file_path', '')
        chunk_index = doc.get('chunk_index', 0)
        
        id_string = f"{file_path}:{chunk_index}:{content[:100]}"
        return hashlib.md5(id_string.encode('utf-8')).hexdigest()
    
    def _find_document_index(self, doc_id: str) -> Optional[int]:
        """尋找文件索引"""
        for i, meta in enumerate(self.metadata):
            if meta.get('doc_id') == doc_id:
                return i
        return None
    
    def _cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """計算餘弦相似度"""
        try:
            if len(vec1) != len(vec2):
                return 0.0
            
            dot_product = sum(a * b for a, b in zip(vec1, vec2))
            norm1 = math.sqrt(sum(a * a for a in vec1))
            norm2 = math.sqrt(sum(a * a for a in vec2))
            
            if norm1 == 0 or norm2 == 0:
                return 0.0
            
            return dot_product / (norm1 * norm2)
            
        except Exception as e:
            logger.error(f"計算餘弦相似度失敗: {e}")
            return 0.0
    
    def _save_data(self) -> None:
        """儲存資料到磁碟"""
        try:
            data_file = self.persist_directory / f"{self.collection_name}.pkl"
            
            data = {
                'documents': self.documents,
                'vectors': self.vectors,
                'metadata': self.metadata,
                'vocabulary': self.embedding_model.vocabulary,
                'idf_scores': self.embedding_model.idf_scores
            }
            
            with open(data_file, 'wb') as f:
                pickle.dump(data, f)
            
            logger.debug(f"資料已儲存到 {data_file}")
            
        except Exception as e:
            logger.error(f"儲存資料失敗: {e}")
    
    def _load_data(self) -> None:
        """從磁碟載入資料"""
        try:
            data_file = self.persist_directory / f"{self.collection_name}.pkl"
            
            if not data_file.exists():
                logger.info("未找到現有資料檔案，使用空資料庫")
                return
            
            with open(data_file, 'rb') as f:
                data = pickle.load(f)
            
            self.documents = data.get('documents', [])
            self.vectors = data.get('vectors', [])
            self.metadata = data.get('metadata', [])
            self.embedding_model.vocabulary = data.get('vocabulary', {})
            self.embedding_model.idf_scores = data.get('idf_scores', {})
            
            logger.info(f"成功載入 {len(self.documents)} 個文件")
            
        except Exception as e:
            logger.error(f"載入資料失敗: {e}")
            # 如果載入失敗，使用空資料庫
            self.documents = []
            self.vectors = []
            self.metadata = []


class KnowledgeBase:
    """知識庫管理器"""
    
    def __init__(self, config):
        self.config = config
        self.document_parser = DocumentParser()
        self.text_splitter = TextSplitter(
            chunk_size=config.knowledge_base.chunk_size,
            chunk_overlap=config.knowledge_base.chunk_overlap
        )
        self.vector_store = SimpleVectorStore(
            collection_name=config.vector_db.collection_name,
            persist_directory=config.knowledge_base.vector_db_dir
        )
    
    def ingest_document(self, file_path: str) -> bool:
        """匯入單個文件"""
        try:
            logger.info(f"開始匯入文件: {file_path}")
            
            # 解析文件
            doc_data = self.document_parser.parse_document(file_path)
            
            # 切分文本
            chunks = self.text_splitter.split_text(
                doc_data['content'],
                metadata={
                    'file_path': doc_data['file_path'],
                    'file_name': doc_data['file_name'],
                    'file_type': doc_data['file_type'],
                    'size': doc_data['size'],
                    'modified_time': doc_data['modified_time']
                }
            )
            
            # 準備文件資料
            documents = []
            for chunk in chunks:
                doc = {
                    'content': chunk['content'],
                    'file_path': doc_data['file_path'],
                    'chunk_index': chunk['chunk_index'],
                    'metadata': chunk['metadata'],
                    'timestamp': doc_data['modified_time']
                }
                documents.append(doc)
            
            # 添加到向量資料庫
            self.vector_store.add_documents(documents)
            
            logger.info(f"成功匯入文件: {file_path}，共 {len(documents)} 個片段")
            return True
            
        except Exception as e:
            logger.error(f"匯入文件失敗 {file_path}: {e}")
            return False
    
    def remove_document(self, file_path: str) -> bool:
        """移除文件"""
        try:
            self.vector_store.delete_documents(file_path)
            logger.info(f"成功移除文件: {file_path}")
            return True
            
        except Exception as e:
            logger.error(f"移除文件失敗 {file_path}: {e}")
            return False
    
    def search(self, query: str, k: int = 5, threshold: float = 0.1) -> List[Dict[str, Any]]:
        """搜尋知識庫"""
        try:
            results = self.vector_store.similarity_search(query, k, threshold)
            logger.info(f"搜尋查詢: '{query}'，返回 {len(results)} 個結果")
            return results
            
        except Exception as e:
            logger.error(f"搜尋失敗: {e}")
            return []
    
    def get_stats(self) -> Dict[str, Any]:
        """取得知識庫統計資訊"""
        return self.vector_store.get_collection_info()


# 導入 DocumentParser 和 TextSplitter
from .document_parser import DocumentParser, TextSplitter

