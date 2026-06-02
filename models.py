# מודל הנתונים של המשתמשים, התיקים והחזקות המניות
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base  # absolute import — fixes ImportError

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)

    portfolios = relationship("Portfolio", back_populates="owner")

class Portfolio(Base):
    __tablename__ = "portfolios"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="portfolios")
    holdings = relationship("StockHolding", back_populates="portfolio")

class StockHolding(Base):
    """מניה בודדת בתוך תיק"""
    __tablename__ = "stock_holdings"
    id = Column(Integer, primary_key=True, index=True)
    portfolio_id = Column(Integer, ForeignKey("portfolios.id"))
    ticker = Column(String, index=True)       # e.g. "AAPL"
    quantity = Column(Float)                   # כמות מניות
    purchase_price = Column(Float)             # מחיר קנייה ליחידה

    portfolio = relationship("Portfolio", back_populates="holdings")
