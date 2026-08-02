from pathlib import Path
from langchain.tools import tool

@tool
def list_directory(path: str=".") -> str:
    """
    List all files and directories inside the given path.
    
    """

    root = Path(path)
    if not root.exists():
        return "Directory does not exist."
    items = []

    for item in sorted(root.iterdir()):
        prefix = "📁" if item.is_dir() else "📄"
        items.append(f"{prefix} {item.name}")

    return "\n".join(items)
