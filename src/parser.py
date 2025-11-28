from typing import List
from src.ingestors.base import Ingestor
from src.ingestors.structured import StructuredIngestor
from src.ingestors.text import TextIngestor
from src.ingestors.office import OfficeIngestor
from src.ingestors.pdf import PDFIngestor
from src.schema import BoardSchema

class Parser:
    def __init__(self):
        self.ingestors: List[Ingestor] = [
            StructuredIngestor(),
            TextIngestor(),
            OfficeIngestor(),
            PDFIngestor()
        ]

    def parse_file(self, file_path: str) -> BoardSchema:
        for ingestor in self.ingestors:
            if ingestor.can_handle(file_path):
                return ingestor.parse(file_path)
        
        raise ValueError(f"No suitable ingestor found for file: {file_path}")
