from dataclasses import dataclass


@dataclass
class Listing:
    avito_id: str
    title: str
    price: str
    location: str
    url: str

    seller: str | None = None
    seller_type: str | None = None
    published: str | None = None

    area: str | None = None
    floor: str | None = None
    floors: str | None = None
    rooms: str | None = None

    image: str | None = None