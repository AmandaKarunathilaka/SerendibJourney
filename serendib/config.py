import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(override=True)

# Folders
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
KNOWLEDGE_DIR = DATA_DIR / "knowledge"
CHROMA_DIR = DATA_DIR / "chroma"
OUTPUT_DIR = BASE_DIR / "outputs"

for folder in (KNOWLEDGE_DIR, OUTPUT_DIR):
    folder.mkdir(parents=True, exist_ok=True)

# Keys and model
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
MONGODB_URI = os.getenv("MONGODB_URI")
MONGODB_DB = os.getenv("MONGODB_DB", "serendib")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")
DUFFEL_ACCESS_TOKEN = os.getenv("DUFFEL_ACCESS_TOKEN")


def check_keys():
    """Stop early with a clear message if a required key is missing."""
    missing = [name for name, value in {
        "OPENAI_API_KEY": OPENAI_API_KEY,
        "MONGODB_URI": MONGODB_URI,
    }.items() if not value]
    if missing:
        raise RuntimeError(f"Missing in .env: {', '.join(missing)}")