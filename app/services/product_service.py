from app.repositories.product_repository import ProductRepository
from app.schemas.product import (
    ProductCreate,
    ProductPatch,
    ProductUpdate,
)


class ProductNotFoundError(Exception):
    def __init__(self, product_id: int) -> None:
        self.product_id = product_id
        super().__init__(f"Product {product_id} was not found")


class ProductService:
    def __init__(self, repository: ProductRepository) -> None:
        self.repository = repository

    def create(self, payload: ProductCreate):
        return self.repository.create(payload.model_dump())

    def get(self, product_id: int):
        product = self.repository.get_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)
        return product

    def list(
        self,
        *,
        search: str | None,
        category: str | None,
        is_available: bool | None,
        skip: int,
        limit: int,
    ):
        return self.repository.list(
            search=search,
            category=category,
            is_available=is_available,
            skip=skip,
            limit=limit,
        )

    def replace(self, product_id: int, payload: ProductUpdate):
        product = self.repository.get_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)
        return self.repository.update(product, payload.model_dump())

    def patch(self, product_id: int, payload: ProductPatch):
        product = self.repository.get_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)
        changes = payload.model_dump(exclude_unset=True)
        return self.repository.update(product, changes)

    def delete(self, product_id: int) -> None:
        product = self.repository.get_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)
        self.repository.delete(product)
