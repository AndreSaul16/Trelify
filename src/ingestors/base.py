from abc import ABC, abstractmethod
from typing import Any
from src.schema import BoardSchema

class Ingestor(ABC):
    @abstractmethod
    def can_handle(self, file_path: str) -> bool:
        """Returns True if this ingestor can handle the given file."""
        pass

    @abstractmethod
    def parse(self, file_path: str) -> BoardSchema:
        """Parses the file and returns a BoardSchema object."""
        pass
