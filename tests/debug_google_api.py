import os
import sys
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

def check_google_api():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("❌ LỖI: Không tìm thấy biến môi trường GOOGLE_API_KEY trong file .env")
        return
        
    print(f"✅ Đã tìm thấy API Key bắt đầu bằng: {api_key[:10]}...")
    
    try:
        genai.configure(api_key=api_key)
        
        print("\n⏳ Đang kết nối tới máy chủ Google để lấy danh sách mô hình...")
        models = genai.list_models()
        
        print("\n✅ Danh sách các mô hình sinh văn bản (LLM) khả dụng của bạn:")
        for m in models:
            if 'generateContent' in m.supported_generation_methods:
                print(f"  - {m.name}")
                
        if not embedding_models:
            print("❌ LỖI: API Key của bạn không có quyền truy cập vào bất kỳ mô hình Embedding nào.")
            
    except Exception as e:
        print(f"❌ LỖI KẾT NỐI API: {e}")
        print("Vui lòng kiểm tra lại xem API Key có copy chính xác chưa, hoặc có bị thừa dấu cách/ngoặc kép không.")

if __name__ == "__main__":
    check_google_api()
