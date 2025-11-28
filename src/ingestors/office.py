import pandas as pd
from src.ingestors.base import Ingestor
from src.schema import BoardSchema, ListModel, Card
import os

class OfficeIngestor(Ingestor):
    def can_handle(self, file_path: str) -> bool:
        return file_path.lower().endswith(('.xlsx', '.xls', '.csv', '.docx'))

    def parse(self, file_path: str) -> BoardSchema:
        ext = os.path.splitext(file_path)[1].lower()
        board_name = os.path.splitext(os.path.basename(file_path))[0]

        if ext in ['.xlsx', '.xls', '.csv']:
            return self._parse_spreadsheet(file_path, board_name)
        elif ext == '.docx':
            return self._parse_docx(file_path, board_name)
        else:
            raise ValueError(f"Unsupported office format: {ext}")

    def _parse_spreadsheet(self, file_path: str, board_name: str) -> BoardSchema:
        if file_path.lower().endswith('.csv'):
            df = pd.read_csv(file_path)
        else:
            df = pd.read_excel(file_path)

        # Assumption: Columns are Lists, Cells are Cards
        lists = []
        for col in df.columns:
            cards = []
            for item in df[col].dropna():
                cards.append(Card(name=str(item)))
            lists.append(ListModel(name=str(col), cards=cards))
        
        return BoardSchema(name=board_name, lists=lists)

    def _parse_docx(self, file_path: str, board_name: str) -> BoardSchema:
        try:
            from docx import Document
        except ImportError:
            raise ImportError("python-docx is required for DOCX support")

        doc = Document(file_path)
        lists = []
        current_list = None
        
        # Heuristics for DOCX:
        # Heading 1 -> Board Name
        # Heading 2 -> List Name
        # Paragraph (Bullet) -> Card
        
        for para in doc.paragraphs:
            text = para.text.strip()
            if not text:
                continue
            
            style = para.style.name.lower()
            
            if 'heading 1' in style:
                board_name = text
            elif 'heading 2' in style or 'heading 3' in style:
                current_list = ListModel(name=text)
                lists.append(current_list)
            elif 'list' in style or text.startswith('- ') or text.startswith('• '):
                if not current_list:
                    current_list = ListModel(name="To Do")
                    lists.append(current_list)
                
                card_name = text.lstrip('-• ').strip()
                current_list.cards.append(Card(name=card_name))
            else:
                 # Description for the last card
                if current_list and current_list.cards:
                    last_card = current_list.cards[-1]
                    if last_card.description:
                        last_card.description += "\n" + text
                    else:
                        last_card.description = text

        return BoardSchema(name=board_name, lists=lists)
