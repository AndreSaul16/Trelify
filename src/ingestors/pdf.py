from src.ingestors.base import Ingestor
from src.ingestors.text import TextIngestor
from src.schema import BoardSchema
import os

class PDFIngestor(Ingestor):
    def can_handle(self, file_path: str) -> bool:
        return file_path.lower().endswith('.pdf')

    def parse(self, file_path: str) -> BoardSchema:
        try:
            from pypdf import PdfReader
        except ImportError:
            raise ImportError("pypdf is required for PDF support")

        reader = PdfReader(file_path)
        text_content = ""
        for page in reader.pages:
            text_content += page.extract_text() + "\n"
        
        # Reuse TextIngestor logic
        text_ingestor = TextIngestor()
        lines = text_content.splitlines()
        
        # Use filename as default board name
        board_name = os.path.splitext(os.path.basename(file_path))[0]
        
        return text_ingestor._parse_lines(lines, default_board_name=board_name)
