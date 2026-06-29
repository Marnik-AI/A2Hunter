from database.models import Listing


def get_fake_listings():
    return [
        Listing(
            avito_id="fake_001",
            title="Квартира от собственника",
            price="12 500 000 ₽",
            location="Москва",
            url="https://www.avito.ru/fake-001"
        ),
        Listing(
            avito_id="fake_002",
            title="Дом в Московской области",
            price="7 900 000 ₽",
            location="Московская область",
            url="https://www.avito.ru/fake-002"
        )
    ]