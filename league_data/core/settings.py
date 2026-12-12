from pathlib import Path
from dotenv import load_dotenv

# core/settings.py -> core -> league_data -> project root
ROOT_PATH = Path(__file__).resolve().parents[2]
ENV_PATH = ROOT_PATH / ".env"
CONFIG_PATH = ROOT_PATH / "config"


def load_env() -> None:
    if not load_dotenv(ENV_PATH):
        raise FileNotFoundError(f"No .env found at {ENV_PATH}")
