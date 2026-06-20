import os
import requests

def load_document(url: str) -> str:
    """
    Load a document from a given URL.
    Args:
        url (str): The URL of the document to load.
    Returns:
        str: The content of the loaded document.
    """
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text