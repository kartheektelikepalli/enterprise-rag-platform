from dataclasses import dataclass, field
from typing import Any
from uuid import UUID, uuid4
from datetime import datetime


@dataclass
class Document:
    title: str
    content: str
    source: str
    url: str
    file_type: str

    id: UUID = field(default_factory=uuid4)
    checksum: str = ""

    metadata: dict[str, Any] = field(default_factory=dict)

    created_at: datetime | None = None
    updated_at: datetime | None = None
    ingested_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        required_fields = [
            "title",
            "source",
            "url",
            "file_type"
        ]

        for field_name in required_fields:
            value = getattr(self, field_name)

            if not value.strip():
                raise ValueError(f"'{field_name}' cannot be empty.")