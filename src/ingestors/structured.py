import json
import yaml
import os
from src.ingestors.base import Ingestor
from src.schema import BoardSchema

class StructuredIngestor(Ingestor):
    def can_handle(self, file_path: str) -> bool:
        return file_path.lower().endswith(('.json', '.yaml', '.yml'))

    def parse(self, file_path: str) -> BoardSchema:
        with open(file_path, 'r', encoding='utf-8') as f:
            if file_path.lower().endswith('.json'):
                data = json.load(f)
            else:
                data = yaml.safe_load(f)
        
        return BoardSchema(**data)
