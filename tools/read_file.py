from pathlib import Path
from langchain.tools import tool

@tool
def read_file(path: str) -> str:
    """
    Read the contents of a text file
    """

    file = Path(path)
    if not file.exists():
        return "File does not found."
    if file.is_dir():
        return "Path is a directory, not a file."
    
    try:
        return file.read_text(encoding="utf-8")
    except Exception as e:
        return str(e)