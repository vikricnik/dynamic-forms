from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="My Backend API",
    description="API documentation powered by FastAPI and Swagger UI.",
    version="1.0.0",
)


class Item(BaseModel):
    name: str = Field(..., examples=["Wireless Mouse"])
    price: float = Field(..., gt=0, examples=[29.99])
    in_stock: bool = True


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


@app.post("/items/", response_model=Item, tags=["Items"])
def create_item(item: Item):
    """Create a new item and return it."""
    return item
