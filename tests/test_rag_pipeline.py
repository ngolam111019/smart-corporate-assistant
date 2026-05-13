import os
import sys

# Thêm đường dẫn gốc để import module app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.rag_service import RAGService
from app.core.config import settings

def run_test():
    if not settings.GOOGLE_API_KEY:
        print("❌ LỖI: Bạn chưa cung cấp GOOGLE_API_KEY trong file .env")
        return

    print("=== BẮT ĐẦU KIỂM THỬ PHASE 3: RAG PIPELINE ===")
    
    try:
        print("\n⏳ Đang khởi tạo RAG Pipeline và tải LLM...")
        rag_service = RAGService(table_name="policies_v2")
        query_engine = rag_service.get_query_engine()
        print("✅ Khởi tạo thành công! Trợ lý ảo đã sẵn sàng.\n")
        
        # Danh sách các câu hỏi test
        questions = [
            "Nếu đi trễ quá 3 lần thì bị phạt thế nào?",      # Câu có trong data sample.txt
            "Tôi có được hỗ trợ tiền ăn trưa không?",         # Câu có trong data sample.txt
            "Thời gian thử việc của kỹ sư là bao lâu?",       # Câu có trong data chinh_sach.txt
            "Hôm nay giá vàng thế giới là bao nhiêu?"          # Câu KHÔNG CÓ trong data -> Kiểm tra chống hallucination
        ]
        
        for i, q in enumerate(questions):
            print(f"👤 Người dùng: {q}")
            print("🤖 Trợ lý đang suy nghĩ (Truy xuất DB & Sinh text)...")
            
            # Thực thi query RAG
            response = query_engine.query(q)
            
            print(f"👉 Trả lời:\n{response.response}\n")
            print("-" * 60 + "\n")
            
    except Exception as e:
        print(f"\n❌ Có lỗi xảy ra: {e}")
        print("Lưu ý: Hãy đảm bảo Docker chứa pgvector vẫn đang chạy.")

if __name__ == "__main__":
    run_test()
