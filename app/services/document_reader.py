from pathlib import Path
from typing import List
from llama_index.core import SimpleDirectoryReader
from llama_index.core.schema import Document

class DocumentReaderService:
    @staticmethod
    def load_documents_from_directory(directory_path: str) -> List[Document]:
        """
        Đọc tất cả các file (PDF, Word, txt...) từ một thư mục.
        Sử dụng SimpleDirectoryReader của LlamaIndex để tự động nhận diện và trích xuất text.
        """
        reader = SimpleDirectoryReader(input_dir=directory_path, recursive=True)
        return reader.load_data()

    @staticmethod
    def load_document_from_file(file_path: str) -> List[Document]:
        """
        Đọc dữ liệu từ một file duy nhất (PDF, Word...).
        """
        reader = SimpleDirectoryReader(input_files=[file_path])
        return reader.load_data()
