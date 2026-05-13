from fastapi import APIRouter
from app.api.endpoints import chat, admin

api_router = APIRouter()

# Đăng ký các nhóm API
api_router.include_router(chat.router, tags=["Nhân viên - Trợ lý ảo"])
api_router.include_router(admin.router, prefix="/admin", tags=["Quản trị viên - Dữ liệu"])
