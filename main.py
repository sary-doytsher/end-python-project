# ייבוא ספריות ויצירת אפליקציית FastAPI
from fastapi import FastAPI
from database import engine, Base
from routers import users, portfolios

app = FastAPI()

# יצירת טבלאות בבסיס הנתונים
Base.metadata.create_all(bind=engine)

# רישום ראוטים
app.include_router(users.router)
app.include_router(portfolios.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Smart Finance Dashboard"}
