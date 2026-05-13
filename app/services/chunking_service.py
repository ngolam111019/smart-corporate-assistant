from typing import List
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.schema import Document, BaseNode

class SemanticChunkingService:
    def __init__(self, chunk_size: int = 512, chunk_overlap: int = 50):
        """
        Khởi tạo Chunking Service với cấu hình kích thước chunk và độ chồng lấp.
        Sử dụng SentenceSplitter để đảm bảo văn bản được cắt ở cuối câu, giữ trọn vẹn ngữ nghĩa.
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.parser = SentenceSplitter(
            chunk_size=self.chunk_size, 
            chunk_overlap=self.chunk_overlap
        )

    def chunk_documents(self, documents: List[Document]) -> List[BaseNode]:
        """
        Chia nhỏ danh sách các Document thành các Node (Chunk) với metadata đi kèm.
        """
        nodes = self.parser.get_nodes_from_documents(documents)
        return nodes
