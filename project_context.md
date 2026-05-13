# Smart Corporate Assistant - Project Context

## Project Overview
**Mục tiêu hệ thống:** 
Dự án 'Smart Corporate Assistant' là một hệ thống RAG (Retrieval-Augmented Generation) được thiết kế để tự động trả lời các câu hỏi liên quan đến chính sách nội bộ của công ty dựa trên nguồn dữ liệu tài liệu dạng PDF và Word. 
Hệ thống được định hướng xây dựng theo kiến trúc Microservice để dễ dàng mở rộng và tích hợp vào các nền tảng HRM/ERP hiện tại của doanh nghiệp.

## Tech Stack dự kiến
- **Ngôn ngữ:** Python
- **Framework:** FastAPI
- **RAG Framework:** LlamaIndex
- **Vector Database:** pgvector (PostgreSQL extension)
- **Mô hình Ngôn ngữ (LLM / Embedding):** Google Gemini API (Thay thế cho OpenAI để tối ưu chi phí demo)

## Architecture Diagram

```text
[Data Ingestion (PDF/Word)] 
           │
           ▼
[Semantic Chunking]
           │
           ▼
[Vector DB (pgvector) & Embedding] 
           │
           ▼
[Retrieval (Hybrid Search)]
           │
           ▼
[LLM (OpenAI API)]
           │
           ▼
[Response to User / HRM / ERP]
```

## Phases of Development

### Phase 1: Data Ingestion & Semantic Chunking (Xử lý tài liệu)
- Xây dựng module nhận, đọc và trích xuất nội dung từ các định dạng tài liệu (PDF, Word).
- Thực hiện chia nhỏ văn bản (chunking) theo ngữ nghĩa (semantic) để giữ nguyên vẹn context.

### Phase 2: Vector Database Setup (pgvector) & Embedding
- Cài đặt và cấu hình PostgreSQL với extension pgvector.
- Tích hợp mô hình nhúng (Embedding Model) để biến đổi các đoạn chunk thành vector.
- Lưu trữ các vector và metadata tương ứng vào database.

### Phase 3: RAG Pipeline & Retrieval Logic (Hybrid Search)
- Xây dựng cơ chế truy xuất (Retrieval) tìm kiếm các văn bản liên quan.
- Tích hợp Hybrid Search (kết hợp vector search và keyword search) để tối ưu hóa kết quả tìm kiếm.
- Đưa context tìm được vào LLM để sinh ra câu trả lời chính xác.

### Phase 4: API, RBAC (Phân quyền Role-based) và Testing
- Hoàn thiện các API endpoint bằng FastAPI.
- Xây dựng cơ chế xác thực và phân quyền (Role-Based Access Control) để giới hạn quyền truy cập tài liệu.
- Thực hiện các khâu Testing (Unit Test, Integration Test) và chuẩn bị tích hợp với HRM/ERP.

## Current Status
**Tuyệt vời! Dự án đã hoàn thành 100%:** 
- **[Đã xong]** Phase 1: Data Ingestion & Semantic Chunking (Xong đọc file và chia chunk).
- **[Đã xong]** Phase 2: Vector DB (pgvector) & Embedding (Xong cấu hình Docker DB và pipeline Google Gemini Embedding).
- **[Đã xong]** Phase 3: RAG Pipeline & Retrieval Logic (Đã tích hợp RAG với mô hình siêu thông minh `Gemini-3.1-flash-lite`, chống bịa chuyện thành công).
- **[Đã xong]** Phase 4: API, RBAC & Deployment (Đóng gói thành Web Server bằng FastAPI, bảo mật Token 2 lớp Admin/Employee).
