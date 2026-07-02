from database.models import Listing


class ListingFilter:
    """Фильтрует объявления."""

    KEYWORDS = [
        "квартира",
        "дом",
        "студия",
        "апартаменты",
        "недвижимость",
        "комната",
        "таунхаус",
        "участок",
        "помещение",
        "гараж",
    ]

    def is_real_estate(self, listing: Listing) -> bool:
        text = f"{listing.title} {listing.location}".lower()

        return any(keyword in text for keyword in self.KEYWORDS)