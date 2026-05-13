from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer(
    description="Nhập token theo định dạng mặc định (không cần gõ thêm chữ Bearer). Ví dụ: **employee-secret-token** hoặc **admin-secret-token**"
)

def get_current_user_role(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    """
    Hàm Dependency của FastAPI dùng để giải mã Token và xác định Role.
    Hỗ trợ 2 token giả lập: 'admin-secret-token' và 'employee-secret-token'
    """
    token = credentials.credentials
    
    # Logic kiểm tra Token đơn giản (RBAC)
    if token == "admin-secret-token":
        return "admin"
    elif token == "employee-secret-token":
        return "employee"
    else:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Token không tồn tại hoặc đã hết hạn."
        )

def require_admin(role: str = Depends(get_current_user_role)) -> str:
    """
    Dependency kiểm tra quyền hạn. Chỉ cho phép role 'admin' đi qua.
    """
    if role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Truy cập bị từ chối: Chỉ có Admin mới được thực hiện hành động này."
        )
    return role
