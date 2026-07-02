from pathlib import Path

from core.logger import logger


class HtmlLoader:
    """Сохраняет страницы."""

    def __init__(self, storage_path: str = "data/pages") -> None:
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(parents=True, exist_ok=True)

    def save_html(self, filename: str, html: str) -> Path:
        file_path = self.storage_path / filename
        file_path.write_text(html, encoding="utf-8")
        logger.info(f"HTML сохранён: {file_path}")
        return file_path

    def save_text(self, filename: str, text: str) -> Path:
        file_path = self.storage_path / filename
        file_path.write_text(text, encoding="utf-8")
        logger.info(f"Текст сохранён: {file_path}")
        return file_path

    def copy_to_samples(self, source_path: Path, filename: str) -> Path:
        samples_path = Path("samples/pages")
        samples_path.mkdir(parents=True, exist_ok=True)

        target_path = samples_path / filename
        target_path.write_text(source_path.read_text(encoding="utf-8"), encoding="utf-8")

        logger.info(f"Образец страницы сохранён: {target_path}")

        return target_path