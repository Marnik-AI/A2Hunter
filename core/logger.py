from loguru import logger
import sys

logger.remove()

logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
           "<level>{level}</level> | "
           "<cyan>{message}</cyan>",
    level="INFO"
)

logger.add(
    "logs/a2hunter.log",
    rotation="10 MB",
    retention="30 days",
    encoding="utf-8",
    level="DEBUG"
)