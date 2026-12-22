
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader


DATA_DIR = Path("data/raw")


def load_documents():

    documents = []

    for file_path in DATA_DIR.rglob("*"):

        if not file_path.is_file():
            continue

        if file_path.suffix.lower() == ".txt":

            loader = TextLoader(
                str(file_path),
                encoding="utf-8"
            )

            loaded_docs = loader.load()

        elif file_path.suffix.lower() == ".pdf":

            loader = PyPDFLoader(str(file_path))

            loaded_docs = loader.load()

        else:
            continue

        for document in loaded_docs:

            document.metadata["destination"] = file_path.parent.name
            document.metadata["source"] = file_path.name
            document.metadata["doc_type"] = file_path.suffix.lower()

        documents.extend(loaded_docs)

    return documents
