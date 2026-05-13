import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.document_reader import DocumentReaderService
from app.services.chunking_service import SemanticChunkingService
from app.services.embedding_service import EmbeddingService
from app.core.config import settings
from llama_index.core import VectorStoreIndex

def run_test():
    # Kiểm tra biến môi trường
    if not settings.GOOGLE_API_KEY:
        print("❌ LỖI: Bạn chưa cung cấp GOOGLE_API_KEY trong file .env")
        print("Vui lòng lấy API Key tại https://aistudio.google.com/app/apikey và thêm vào .env")
        return

    print("=== BẮT ĐẦU KIỂM THỬ PHASE 2: VECTOR DB & EMBEDDING ===")
    
    try:
        # 1. Ingestion (Tái sử dụng Phase 1)
        print("\n[1/4] Đọc tài liệu từ 'mock_data'...")
        documents = DocumentReaderService.load_documents_from_directory("mock_data")
        
        # 2. Chunking (Tái sử dụng Phase 1)
        print("\n[2/4] Đang chia chunk...")
        chunker = SemanticChunkingService(chunk_size=128, chunk_overlap=0)
        nodes = chunker.chunk_documents(documents)
        print(f"✅ Đã tạo {len(nodes)} chunks.")
        
        # 3. Embedding & Lưu Database
        print("\n[3/4] Đang gửi qua Google API để chuyển thành Vector và lưu vào pgvector...")
        embed_service = EmbeddingService(table_name="policies_v2")
        index = embed_service.embed_and_store_nodes(nodes)
        print("✅ Đã lưu thành công vào Database!")
        
        # 4. Truy vấn thử nghiệm (Vector Search)
        print("\n[4/4] Thử nghiệm Vector Search...")
        query_text = "Nhân viên làm thêm giờ cuối tuần được tính lương thế nào?"
        print(f"Câu hỏi: '{query_text}'")
        
        # Tạo retriever để tìm top 2 chunk giống nhất
        retriever = index.as_retriever(similarity_top_k=2)
        results = retriever.retrieve(query_text)
        
        print("\nKết quả tìm thấy từ DB:")
        for i, res in enumerate(results):
            print(f"  [Top {i+1} | Score: {res.score:.3f}] - {res.node.text}")
            
    except Exception as e:
        print(f"\n❌ Lỗi: {e}")
        print("Lưu ý: Bạn đã chạy 'docker-compose up -d' để bật Database chưa?")

if __name__ == "__main__":
    run_test()
