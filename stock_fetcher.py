import ssl
import time
from requests.adapters import HTTPAdapter
import requests
import urllib3
import yfinance as yf

# ביטול אזהרות ה-SSL בשל העקיפה
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class SSLIgnoreAdapter(HTTPAdapter):

    def init_poolmanager(self, *args, **kwargs):
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        ctx.set_ciphers("DEFAULT@SECLEVEL=1")
        kwargs["ssl_context"] = ctx
        super().init_poolmanager(*args, **kwargs)


# יצירת ה-Session פעם אחת מחוץ לפונקציה כדי לשמור על החיבור פתוח (מונע Rate Limit)
shared_session = requests.Session()
shared_session.verify = False
adapter = SSLIgnoreAdapter()
shared_session.mount("https://", adapter)
shared_session.mount("http://", adapter)

shared_session = requests.Session()
shared_session.verify = False
adapter = SSLIgnoreAdapter()
shared_session.mount("https://", adapter)
shared_session.mount("http://", adapter)
shared_session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
})

def get_realtime_price(ticker: str) -> dict:
    stock = yf.Ticker(ticker, session=shared_session)
    """Fetch the latest available price info for a given stock ticker.

    Args:
        ticker: Stock symbol, e.g. 'AAPL', 'TSLA'
        session: The persistent requests session to reuse.

    Returns:
        dict with price details or raises ValueError if ticker is invalid.
    """
    # העברת ה-session הקבוע לאובייקט ה-Ticker
    info = stock.fast_info

    if not info:
        raise ValueError(f"Could not retrieve data for ticker: {ticker}")

    # תיקון: שימוש ב-info.last_price במקום info.history()
    return {
        "ticker": ticker.upper(),
        "current_price": info.last_price,  # מתוקן
        "previous_close": info.previous_close,
        "open": info.open,
        "day_high": info.day_high,
        "day_low": info.day_low,
        "volume": info.last_volume,
        "currency": info.currency,
    }


def poll_price(ticker: str, interval: int = 60):
    """Poll stock price every `interval` seconds."""
    print(f"Polling {ticker} every {interval}s. Press Ctrl+C to stop.\n")
    while True:
        try:
            # מעבירים את ה-shared_session לפונקציה
            data = get_realtime_price(ticker)
            print(
                f"[{ticker}] Price: {data['current_price']:.2f} | High: {data['day_high']:.2f} | Low: {data['day_low']:.2f}"
            )
        except Exception as e:
            print(f"Error: {e}")

        # השהיה בין בקשה לבקשה (לפחות 60 שניות זה מצוין כדי לא להיחסם)
        time.sleep(interval)


if __name__ == "__main__":
    # הרצת בדיקה בודדת
    try:
        data = get_realtime_price("AAPL")
        for key, value in data.items():
            print(f"{key}: {value}")
    except Exception as e:
        print(f"Main Error: {e}")

    print("\n" + "=" * 40 + "\n")

    # הפעלת הפולינג (ניתן לבטל חסימה של השורה הבאה כדי להריץ רציף)
    # poll_price("AAPL", interval=60)