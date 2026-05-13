from fastapi import APIRouter, Depends, HTTPException
from app.api.dependencies import require_admin
from app.services.document_reader import DocumentReaderService
from app.services.chunking_service import SemanticChunkingService
from app.services.embedding_service import EmbeddingService
import os

router = APIRouter()

@router.post("/sync-documents")
async def sync_documents(role: str = Depends(require_admin)): # Chỉ Admin mới qua được cửa này
    """
    Kích hoạt tiến trình tự động đọc tài liệu mới, chia chunk và lưu vào Vector Database.
    Chỉ có Admin mới được phép gọi API này.
    """
    try:
        # 1. Đọc dữ liệu từ folder mock_data (nằm ở thư mục gốc của project)
        data_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../mock_data"))
        documents = DocumentReaderService.load_documents_from_directory(data_dir)
        
        # 2. Chunking (chia nhỏ)
        chunk_service = SemanticChunkingService(chunk_size=128, chunk_overlap=0)
        nodes = chunk_service.chunk_documents(documents)
        
        # 3. Embedding & Lưu Database
        embed_service = EmbeddingService(table_name="policies_v2")
        embed_service.embed_and_store_nodes(nodes)
        
        return {
            "status": "success", 
            "message": f"Đã học xong! Đồng bộ thành công {len(nodes)} đoạn văn bản vào bộ não AI."
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi hệ thống: {str(e)}")
