from dotenv import load_dotenv
import os

load_dotenv()

def get_env(name: str)-> str:
    """Get environment variable value by name."""
    value = os.getenv(name)
    if value is None:
        raise ValueError(f"Environment variable '{name}' not found.")
    return value