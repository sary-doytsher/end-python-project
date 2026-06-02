from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import schemas, models, database
from stock_fetcher import get_realtime_price

router = APIRouter(prefix="/portfolios", tags=["Portfolios"])

@router.post("/", response_model=schemas.Portfolio)
def create_portfolio(portfolio: schemas.PortfolioCreate, db: Session = Depends(database.get_db)):
    # validate the user exists
    db_user = db.query(models.User).filter(models.User.id == portfolio.user_id).first()
    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    db_portfolio = models.Portfolio(name=portfolio.name, user_id=portfolio.user_id)
    db.add(db_portfolio)
    db.commit()
    db.refresh(db_portfolio)
    return db_portfolio


@router.get("/{portfolio_id}/prices")
def get_portfolio_prices(portfolio_id: int, db: Session = Depends(database.get_db)):
    portfolio = db.query(models.Portfolio).filter(models.Portfolio.id == portfolio_id).first()
    if not portfolio:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Portfolio not found")

    prices = []
    for holding in portfolio.holdings:
        try:
            price_data = get_realtime_price(holding.ticker)
            prices.append({
                "ticker": holding.ticker,
                "quantity": holding.quantity,
                "purchase_price": holding.purchase_price,
                "current_price": price_data["current_price"],
                "current_value": holding.quantity * price_data["current_price"],
            })
        except ValueError:
            prices.append({"ticker": holding.ticker, "error": "Price unavailable"})

    return prices
