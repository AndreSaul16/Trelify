import re
from src.ingestors.base import Ingestor
from src.schema import BoardSchema, ListModel, Card

class TextIngestor(Ingestor):
    def can_handle(self, file_path: str) -> bool:
        return file_path.lower().endswith(('.txt', '.md', '.markdown'))

    def parse(self, file_path: str) -> BoardSchema:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        return self._parse_lines(lines)

    def _parse_lines(self, lines: list[str], default_board_name: str = "Imported Board") -> BoardSchema:
        board_name = default_board_name
        lists = []
        current_list = None
        
        # Simple Heuristics:
        # # Title -> Board Name (if first) or List Name
        # ## List Name
        # - Card Name
        
        for line in lines:
            line = line.strip()
            if not line:
                continue

            if line.startswith('# '):
                board_name = line[2:].strip()
            elif line.startswith('## ') or (not line.startswith('-') and not current_list):
                # New List
                list_name = line.lstrip('#').strip()
                current_list = ListModel(name=list_name)
                lists.append(current_list)
            elif line.startswith('- ') or line.startswith('* '):
                # New Card
                if not current_list:
                    # Create default list if none exists
                    current_list = ListModel(name="To Do")
                    lists.append(current_list)
                
                card_name = line[2:].strip()
                current_list.cards.append(Card(name=card_name))
            else:
                # Description for the last card
                if current_list and current_list.cards:
                    last_card = current_list.cards[-1]
                    if last_card.description:
                        last_card.description += "\n" + line
                    else:
                        last_card.description = line

        return BoardSchema(name=board_name, lists=lists)
