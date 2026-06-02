# This file defines the Pydantic models (schemas) for the FastAPI application.
from pydantic import BaseModel

class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int

    class Config:
        orm_mode = True

class PortfolioBase(BaseModel):
    name: str

class PortfolioCreate(PortfolioBase):
    user_id: int   # added so creation knows which user owns the portfolio

class Portfolio(PortfolioBase):
    id: int
    user_id: int

    class Config:
        orm_mode = True

class StockHoldingBase(BaseModel):
    ticker: str
    quantity: float
    purchase_price: float

class StockHoldingCreate(StockHoldingBase):
    pass

class StockHolding(StockHoldingBase):
    id: int
    portfolio_id: int

    class Config:
        orm_mode = True
