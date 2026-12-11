from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.product import Product


class ProductRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, data: dict) -> Product:
        product = Product(**data)
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def get_by_id(self, product_id: int) -> Product | None:
        return self.db.get(Product, product_id)

    def list(
        self,
        *,
        search: str | None,
        category: str | None,
        is_available: bool | None,
        skip: int,
        limit: int,
    ) -> list[Product]:
        statement = select(Product)
        if search:
            statement = statement.where(
                Product.name.ilike(f"%{search.strip()}%")
            )
        if category:
            statement = statement.where(
                Product.category.ilike(category.strip())
            )
        if is_available is not None:
            statement = statement.where(Product.is_available == is_available)
        statement = statement.order_by(Product.id).offset(skip).limit(limit)
        return list(self.db.scalars(statement).all())

    def update(self, product: Product, data: dict) -> Product:
        for field, value in data.items():
            setattr(product, field, value)
        self.db.commit()
        self.db.refresh(product)
        return product

    def delete(self, product: Product) -> None:
        self.db.delete(product)
        self.db.commit()
