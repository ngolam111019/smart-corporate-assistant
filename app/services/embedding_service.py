import os
from typing import List
from llama_index.core.schema import BaseNode
from llama_index.core import VectorStoreIndex, StorageContext
from llama_index.embeddings.gemini import GeminiEmbedding
from app.db.vector_store import get_vector_store
from app.core.config import settings

class EmbeddingService:
    def __init__(self, table_name: str = "policies_v2"):
        """
        Khởi tạo dịch vụ Embedding.
        Sử dụng mô hình Google Gemini text-embedding-004 hoàn toàn miễn phí.
        """
        # LlamaIndex cần biến môi trường GOOGLE_API_KEY
        if settings.GOOGLE_API_KEY:
            os.environ["GOOGLE_API_KEY"] = settings.GOOGLE_API_KEY
            
        # Khởi tạo mô hình Embedding của Google
        self.embed_model = GeminiEmbedding(model_name="models/gemini-embedding-001")
        
        # Khởi tạo Vector Store kết nối đến PostgreSQL (pgvector)
        self.vector_store = get_vector_store(table_name=table_name)
        
    def embed_and_store_nodes(self, nodes: List[BaseNode]) -> VectorStoreIndex:
        """
        Nhận danh sách các Chunk (Nodes), gọi Google API để biến thành Vector
        và lưu trữ vào database pgvector.
        """
        print(f"Bắt đầu nhúng {len(nodes)} chunks vào bảng '{self.vector_store.table_name}'...")
        
        # Tạo ngữ cảnh lưu trữ trỏ tới pgvector
        storage_context = StorageContext.from_defaults(vector_store=self.vector_store)
        
        # Tạo Index: Quá trình này sẽ tự động gọi embed_model và lưu vào storage_context
        index = VectorStoreIndex(
            nodes, 
            storage_context=storage_context, 
            embed_model=self.embed_model,
            show_progress=True
        )
        return index
