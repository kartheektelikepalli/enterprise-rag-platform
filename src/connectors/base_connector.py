from abc import ABC, abstractmethod
from src.models.document import Document


class BaseConnector(ABC):

    @abstractmethod
    def fetch(self) -> list[Document]:
        """Fetch documents from the underlying source."""
        pass