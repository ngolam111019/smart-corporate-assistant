from llama_index.vector_stores.postgres import PGVectorStore
from app.core.config import settings

def get_vector_store(table_name: str = "policies_v2") -> PGVectorStore:
    """
    Khởi tạo đối tượng kết nối với cơ sở dữ liệu pgvector.
    Lưu ý: Kích thước vector của mô hình Google hiện tại là 3072.
    """
    vector_store = PGVectorStore.from_params(
        database=settings.POSTGRES_DB,
        host=settings.POSTGRES_SERVER,
        password=settings.POSTGRES_PASSWORD,
        port=settings.POSTGRES_PORT,
        user=settings.POSTGRES_USER,
        table_name=table_name,
        embed_dim=3072 # Mô hình Google trả về vector 3072 chiều
    )
    return vector_store
