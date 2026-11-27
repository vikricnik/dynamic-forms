from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from database import Base, DbSession, engine
from fastapi import FastAPI, HTTPException
from models import ItemModel
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None]:
    # Creates tables on startup (use Alembic migrations for production)
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="My Backend API", version="1.0.0", lifespan=lifespan)


class ItemCreate(BaseModel):
    name: str = Field(..., examples=["Wireless Mouse"])
    price: float = Field(..., gt=0, examples=[29.99])
    in_stock: bool = True


class ItemRead(ItemCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)


@app.post("/items/", response_model=ItemRead, tags=["Items"])
def create_item(item: ItemCreate, db: DbSession) -> ItemModel:
    db_item = ItemModel(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


@app.get("/items/", response_model=list[ItemRead], tags=["Items"])
def list_items(db: DbSession) -> list[ItemModel]:
    return list(db.scalars(select(ItemModel)).all())


@app.get("/items/{item_id}", response_model=ItemRead, tags=["Items"])
def get_item(item_id: int, db: DbSession) -> ItemModel:
    db_item = db.get(ItemModel, item_id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item
