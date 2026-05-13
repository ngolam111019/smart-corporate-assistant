from llama_index.core import VectorStoreIndex, PromptTemplate
from llama_index.llms.gemini import Gemini
from llama_index.embeddings.gemini import GeminiEmbedding
from app.db.vector_store import get_vector_store
from app.core.config import settings
import os

class RAGService:
    def __init__(self, table_name: str = "policies_v2"):
        """
        Khởi tạo dịch vụ RAG (Retrieval-Augmented Generation).
        """
        # Thiết lập biến môi trường cho LlamaIndex
        if settings.GOOGLE_API_KEY:
            os.environ["GOOGLE_API_KEY"] = settings.GOOGLE_API_KEY
            
        # 1. Kết nối với Vector Database đã chứa dữ liệu từ Phase 2
        self.vector_store = get_vector_store(table_name=table_name)
        
        # 2. Khởi tạo mô hình Embedding (để mã hóa câu hỏi của người dùng lúc tìm kiếm)
        self.embed_model = GeminiEmbedding(model_name="models/gemini-embedding-001")
        
        # 3. Tạo đối tượng Index từ Vector Store với đúng mô hình Embedding
        self.index = VectorStoreIndex.from_vector_store(
            vector_store=self.vector_store,
            embed_model=self.embed_model
        )
        
        # 4. Khởi tạo LLM (Sử dụng model phù hợp với API Key hiện tại)
        self.llm = Gemini(model="models/gemini-3.1-flash-lite", temperature=0.1)

    def get_query_engine(self):
        """
        Khởi tạo và cấu hình bộ máy truy vấn (Query Engine).
        Kết hợp Vector Search nâng cao và Prompt Engineering.
        """
        # PROMPT ENGINEERING: Ép LLM đóng vai trợ lý và chống bịa chuyện (Hallucination)
        qa_prompt_tmpl_str = (
            "Bạn là trợ lý thông minh của công ty, chuyên giải đáp các thắc mắc về nội quy, chính sách.\n"
            "Dưới đây là các thông tin liên quan (Context) được tìm thấy trong cơ sở dữ liệu nội bộ:\n"
            "---------------------\n"
            "{context_str}\n"
            "---------------------\n"
            "Dựa NHẤT QUÁN vào thông tin trên, hãy trả lời câu hỏi sau đây bằng tiếng Việt một cách lịch sự, súc tích và rõ ràng.\n"
            "Nếu thông tin trên không chứa câu trả lời, hãy nói: 'Tôi xin lỗi, hiện tại tôi không tìm thấy thông tin này trong hệ thống chính sách của công ty.' Tuyệt đối không tự bịa thêm thông tin ngoài tài liệu.\n"
            "Câu hỏi: {query_str}\n"
            "Câu trả lời của bạn: "
        )
        qa_prompt_tmpl = PromptTemplate(qa_prompt_tmpl_str)
        
        # Gắn LLM và Prompt vào hệ thống tìm kiếm
        query_engine = self.index.as_query_engine(
            llm=self.llm,
            similarity_top_k=3, # Lấy 3 đoạn text có ngữ nghĩa giống với câu hỏi nhất
            text_qa_template=qa_prompt_tmpl
        )
        return query_engine
