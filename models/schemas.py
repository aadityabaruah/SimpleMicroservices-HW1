from typing import Optional, List
from pydantic import BaseModel, Field, PositiveInt, constr

class Product(BaseModel):
    id: PositiveInt = Field(..., description="Unique product id")
    name: constr(min_length=1, max_length=100)
    price_cents: PositiveInt
    in_stock: PositiveInt = 0
    tags: Optional[List[constr(min_length=1, max_length=20)]] = None

class OrderItem(BaseModel):
    product_id: PositiveInt
    quantity: PositiveInt

class Order(BaseModel):
    id: PositiveInt
    items: List[OrderItem]
    note: Optional[constr(max_length=200)] = None
