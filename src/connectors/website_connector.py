import requests
from bs4 import BeautifulSoup
from hashlib import sha256

from src.connectors.base_connector import BaseConnector
from src.models.document import Document


class WebsiteConnector(BaseConnector):

    def fetch(self, url: str) -> list[Document]:

        response = requests.get(url)
        response.raise_for_status()

        html = response.text

        soup = BeautifulSoup(html, "html.parser")

        title = (
            soup.title.string.strip()
            if soup.title and soup.title.string
            else url
        )

        content = soup.get_text(separator="\n", strip=True)

        checksum = sha256(content.encode("utf-8")).hexdigest()

        return [
            Document(
                title=title,
                content=content,
                source="website",
                url=url,
                file_type=".html",
                checksum=checksum,
            )
        ]