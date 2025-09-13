from fastapi import FastAPI, HTTPException
from typing import Dict, List
from models.schemas import Product, Order

app = FastAPI(title="SimpleMicroservice")

# super simple in-memory stores
products: Dict[int, Product] = {}
orders: Dict[int, Order] = {}

@app.get("/health")
def health():
    return {"status": "ok"}

# ---------- Products ----------
@app.post("/products", response_model=Product, status_code=201)
def create_product(p: Product):
    if p.id in products:
        raise HTTPException(status_code=409, detail="Product id already exists")
    products[p.id] = p
    return p

@app.get("/products", response_model=List[Product])
def list_products():
    return list(products.values())

@app.get("/products/{pid}", response_model=Product)
def get_product(pid: int):
    if pid not in products:
        raise HTTPException(status_code=404, detail="Product not found")
    return products[pid]

@app.put("/products/{pid}", response_model=Product)
def update_product(pid: int, p: Product):
    if pid != p.id:
        raise HTTPException(status_code=400, detail="Path id and body id must match")
    if pid not in products:
        raise HTTPException(status_code=404, detail="Product not found")
    products[pid] = p
    return p

@app.delete("/products/{pid}", status_code=204)
def delete_product(pid: int):
    if pid not in products:
        raise HTTPException(status_code=404, detail="Product not found")
    del products[pid]
    return

# ---------- Orders ----------
@app.post("/orders", response_model=Order, status_code=201)
def create_order(o: Order):
    if o.id in orders:
        raise HTTPException(status_code=409, detail="Order id already exists")
    # validate items reference existing products
    for item in o.items:
        if item.product_id not in products:
            raise HTTPException(status_code=400, detail=f"Unknown product_id={item.product_id}")
    orders[o.id] = o
    return o

@app.get("/orders", response_model=List[Order])
def list_orders():
    return list(orders.values())

@app.get("/orders/{oid}", response_model=Order)
def get_order(oid: int):
    if oid not in orders:
        raise HTTPException(status_code=404, detail="Order not found")
    return orders[oid]

@app.delete("/orders/{oid}", status_code=204)
def delete_order(oid: int):
    if oid not in orders:
        raise HTTPException(status_code=404, detail="Order not found")
    del orders[oid]
    return
