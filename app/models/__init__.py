from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


from app.models.supplier import Supplier  # noqa: E402, F401
from app.models.item import Item  # noqa: E402, F401
from app.models.product import Product, ProductItem  # noqa: E402, F401
from app.models.marketplace import Marketplace  # noqa: E402, F401
from app.models.listing import Listing  # noqa: E402, F401
