from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="FastAPI Learning API", version="1.0.0")

class ProductIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    price: float = Field(gt=0)

products: dict[int, dict] = {}
next_id = 1

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/products", status_code=201)
def create_product(payload: ProductIn):
    global next_id
    product = {"id": next_id, **payload.model_dump()}
    products[next_id] = product
    next_id += 1
    return product

@app.get("/products")
def list_products(skip: int = 0, limit: int = 10):
    return list(products.values())[skip:skip + min(limit, 100)]

@app.get("/products/{product_id}")
def get_product(product_id: int):
    product = products.get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
