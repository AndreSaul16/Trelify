from src.client import TrelloClient
from src.schema import BoardSchema
from rich.console import Console

console = Console()

class BoardBuilder:
    def __init__(self):
        self.client = TrelloClient()

    def build(self, schema: BoardSchema):
        console.print(f"[bold blue]Building board: {schema.name}[/bold blue]")
        
        # 1. Create Board
        # Note: In a real app, we might check if it exists first. For MVP, we create new.
        board = self.client.create_board(schema.name, schema.description)
        board_id = board['id']
        console.print(f"✅ Created Board: [green]{schema.name}[/green] (ID: {board_id})")

        # 2. Create Lists
        # Trello creates default lists (To Do, Doing, Done). We might want to archive them or use them.
        # For simplicity, we just create our lists.
        for list_model in schema.lists:
            trello_list = self.client.create_list(board_id, list_model.name)
            list_id = trello_list['id']
            console.print(f"  📂 Created List: [cyan]{list_model.name}[/cyan]")

            # 3. Create Cards
            for card_model in list_model.cards:
                card = self.client.create_card(list_id, card_model.name, card_model.description)
                card_id = card['id']
                console.print(f"    📝 Created Card: {card_model.name}")

                # 4. Create Checklists
                for checklist_model in card_model.checklists:
                    checklist = self.client.add_checklist(card_id, checklist_model.name)
                    checklist_id = checklist['id']
                    
                    for item in checklist_model.items:
                        self.client.add_checklist_item(checklist_id, item.name, item.checked)
