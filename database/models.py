from dataclasses import dataclass


@dataclass
class Listing:
    avito_id: str
    title: str
    price: str
    location: str
    url: str