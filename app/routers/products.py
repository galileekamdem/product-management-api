from fastapi import APIRouter, Depends, Path, Query, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.repositories.product_repository import ProductRepository
from app.schemas.product import (
    ProductCreate,
    ProductPatch,
    ProductResponse,
    ProductUpdate,
)
from app.services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["Products"])


def get_service(db: Session = Depends(get_db)) -> ProductService:
    return ProductService(ProductRepository(db))


@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a product",
)
def create_product(
    payload: ProductCreate,
    service: ProductService = Depends(get_service),
) -> ProductResponse:
    return service.create(payload)


@router.get(
    "",
    response_model=list[ProductResponse],
    summary="List, search and filter products",
)
def list_products(
    search: str | None = Query(default=None, min_length=1),
    category: str | None = Query(default=None, min_length=1),
    is_available: bool | None = Query(default=None),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=1000),
    service: ProductService = Depends(get_service),
) -> list[ProductResponse]:
    return service.list(
        search=search,
        category=category,
        is_available=is_available,
        skip=skip,
        limit=limit,
    )


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Retrieve a product",
)
def get_product(
    product_id: int = Path(ge=1),
    service: ProductService = Depends(get_service),
) -> ProductResponse:
    return service.get(product_id)


@router.put(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Replace a product",
)
def replace_product(
    payload: ProductUpdate,
    product_id: int = Path(ge=1),
    service: ProductService = Depends(get_service),
) -> ProductResponse:
    return service.replace(product_id, payload)


@router.patch(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Partially update a product",
)
def patch_product(
    payload: ProductPatch,
    product_id: int = Path(ge=1),
    service: ProductService = Depends(get_service),
) -> ProductResponse:
    return service.patch(product_id, payload)


@router.delete(
    "/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a product",
)
def delete_product(
    product_id: int = Path(ge=1),
    service: ProductService = Depends(get_service),
) -> None:
    service.delete(product_id)
