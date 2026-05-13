import os
import sys
from pathlib import Path

# Cấu hình đường dẫn để có thể import từ module app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.document_reader import DocumentReaderService
from app.services.chunking_service import SemanticChunkingService

def run_test():
    # 1. Tạo thư mục chứa dữ liệu mẫu
    mock_dir = Path("mock_data")
    mock_dir.mkdir(exist_ok=True)
    mock_file = mock_dir / "chinh_sach_nhan_su.txt"
    
    # Đoạn văn bản dài có nhiều câu để test Semantic Chunking (chia theo câu)
    sample_text = (
        "Dự án Smart Corporate Assistant được khởi tạo vào tháng 5. Mục tiêu chính là hỗ trợ nhân viên giải đáp các thắc mắc về nội quy.\n"
        "Công ty quy định thời gian làm việc từ 8h00 sáng đến 17h00 chiều. Nhân viên được nghỉ trưa 1 tiếng từ 12h00 đến 13h00. Nếu nhân viên làm thêm giờ vào cuối tuần, hệ số lương sẽ được tính là 1.5.\n"
        "Về chính sách bảo hiểm, nhân viên chính thức được tham gia BHXH, BHYT đầy đủ theo quy định của pháp luật. Thời gian thử việc đối với kỹ sư là 2 tháng, hưởng 85% lương cơ bản."
    )
    
    with open(mock_file, "w", encoding="utf-8") as f:
        f.write(sample_text)
    
    print("=== BẮT ĐẦU KIỂM THỬ PHASE 1: INGESTION & CHUNKING ===")
    
    try:
        # 2. Test Data Ingestion
        print(f"\n[1/2] Đang đọc tài liệu từ thư mục '{mock_dir}'...")
        documents = DocumentReaderService.load_documents_from_directory(str(mock_dir))
        
        print(f"✅ Đã tải thành công {len(documents)} tài liệu.")
        for doc in documents:
            print(f"  - Tên file: {doc.metadata.get('file_name')}")
            print(f"  - Độ dài nội dung: {len(doc.text)} ký tự")
        
        # 3. Test Semantic Chunking
        print("\n[2/2] Đang thực hiện Semantic Chunking...")
        # Đặt chunk_size lớn hơn (128) để chứa trọn vẹn câu văn, không cắt ngang từ
        chunker = SemanticChunkingService(chunk_size=128, chunk_overlap=0)
        nodes = chunker.chunk_documents(documents)
        
        print(f"✅ Đã chia văn bản thành {len(nodes)} chunks (nodes).")
        print("\n[Chi tiết các chunk được tạo ra]:\n")
        for i, node in enumerate(nodes):
            print(f"--- CHUNK {i+1} ---")
            print(f"Metadata (trích xuất): {{'file_name': '{node.metadata.get('file_name')}'}}")
            print(f"Text:\n{node.text}\n")
            
    except Exception as e:
        print(f"❌ Có lỗi xảy ra trong quá trình test: {e}")
        
    print("=== HOÀN TẤT KIỂM THỬ ===")

if __name__ == "__main__":
    run_test()
