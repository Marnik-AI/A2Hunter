from pathlib import Path

from core.logger import logger


class HtmlLoader:
    """Сохраняет и загружает HTML/текст страниц."""

    def __init__(self, storage_path: str = "data/pages") -> None:
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(parents=True, exist_ok=True)

    def save_page_text(self, filename: str, content: str) -> Path:
        file_path = self.storage_path / filename
        file_path.write_text(content, encoding="utf-8")

        logger.info(f"Страница сохранена: {file_path}")

        return file_path