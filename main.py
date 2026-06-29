from core.logger import logger
from config.settings import APP_NAME, DEBUG
from database.database import init_database
from database.models import Listing
from database.repository import add_listing, listing_exists

logger.info(f"{APP_NAME} запущен")

if DEBUG:
    logger.info("Режим отладки включён")

init_database()
logger.info("База данных готова")

test_listing = Listing(
    avito_id="test_002",
    title="Тестовый дом",
    price="15 000 000 ₽",
    location="Московская область",
    url="https://www.avito.ru/test-house"
)

add_listing(test_listing)
if listing_exists(test_listing.avito_id):
    logger.info("Объявление уже существует в базе")
else:
    logger.info("Объявление новое")

logger.info("Тестовое объявление через модель сохранено")
from services.avito_service import AvitoService

service = AvitoService()
service.start()