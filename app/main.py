from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.router import api_router
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Hệ thống Microservice RAG - Tự động hóa tư vấn nội quy, chính sách doanh nghiệp",
    version="1.0.0"
)

# Cấu hình CORS để các Frontend (React/Vue) có quyền gọi được API này
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Gắn router tổng
app.include_router(api_router, prefix="/api/v1")

@app.get("/", tags=["Hệ thống"])
def read_root():
    return {
        "message": "Welcome to Smart Corporate Assistant API",
        "swagger_docs": "Truy cập /docs để xem toàn bộ danh sách API",
        "status": "Running smoothly!"
    }
