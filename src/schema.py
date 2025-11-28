from typing import List, Optional
from pydantic import BaseModel, Field

class ChecklistItem(BaseModel):
    name: str
    checked: bool = False

class Checklist(BaseModel):
    name: str
    items: List[ChecklistItem] = []

class Card(BaseModel):
    name: str
    description: Optional[str] = None
    labels: List[str] = []
    checklists: List[Checklist] = []
    due: Optional[str] = None
    members: List[str] = []

class ListModel(BaseModel):
    name: str
    cards: List[Card] = []

class Label(BaseModel):
    name: str
    color: str

class BoardSchema(BaseModel):
    name: str
    description: Optional[str] = None
    labels: List[Label] = []
    lists: List[ListModel] = []
