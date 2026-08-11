from pathlib import Path
from hashlib import sha256

from src.models.document import Document
from configs.file_types import (
    SUPPORTED_EXTENSIONS,
    SUPPORTED_FILENAMES,
)

class LocalFolderConnector:

    SUPPORTED_EXTENSIONS = SUPPORTED_EXTENSIONS
    SUPPORTED_FILENAMES = SUPPORTED_FILENAMES

    def fetch(self, folder_path: str, source: str = "local_folder") -> list[Document]:
        documents = []

        root = Path(folder_path)

        for file_path in root.rglob("*"):

            if not file_path.is_file():
                continue

            if (
                file_path.suffix.lower() not in self.SUPPORTED_EXTENSIONS
                and file_path.name not in self.SUPPORTED_FILENAMES
            ):
                continue

            content = file_path.read_text(encoding="utf-8")

            checksum = sha256(content.encode("utf-8")).hexdigest()

            document = Document(
                title=file_path.stem,
                content=content,
                source=source,
                url=str(file_path.resolve()),
                file_type = (
                    file_path.suffix.lower()
                    if file_path.suffix
                    else file_path.name
                ),
                checksum=checksum,
            )

            documents.append(document)

        return documents