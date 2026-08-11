import shutil
import subprocess
from pathlib import Path

from src.connectors.base_connector import BaseConnector
from src.connectors.local_folder_connector import LocalFolderConnector
from src.models.document import Document


class GitHubConnector(BaseConnector):

    def __init__(self):
        self.local_folder_connector = LocalFolderConnector()

    def fetch(self, repository_url: str, branch: str = "main") -> list[Document]:

        repository_name = repository_url.rstrip("/").split("/")[-1]

        clone_directory = Path("data/raw/github") / repository_name

        if clone_directory.exists():
            shutil.rmtree(clone_directory)

        subprocess.run(
            [
                "git",
                "clone",
                "--branch",
                branch,
                repository_url,
                str(clone_directory),
            ],
            check=True,
        )

        return self.local_folder_connector.fetch(str(clone_directory), source="github")