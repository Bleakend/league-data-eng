import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler

# core/logging_config.py -> core -> league_data -> project root
ROOT_PATH = Path(__file__).resolve().parents[2]


def setup_logging(log_file, level=logging.INFO):
    log_path = ROOT_PATH / "logs" / f"{log_file}.log"
    console = logging.StreamHandler()
    file_handler = RotatingFileHandler(
        log_path,
        maxBytes=1024 * 1024,
        backupCount=5,
    )
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(filename)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[console, file_handler]
    )
