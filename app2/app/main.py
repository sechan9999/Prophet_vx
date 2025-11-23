from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import app.data as data

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Show filtered NASDAQ top-100 rising stocks."""
    # data.get_filtered_stocks() returns a list of dicts with keys:
    # ticker, name, pct_change_5d, market_cap
    stocks = data.get_filtered_stocks()
    return templates.TemplateResponse("index.html", {"request": request, "stocks": stocks})

@app.get("/stock/{ticker}", response_class=HTMLResponse)
async def stock_page(request: Request, ticker: str):
    """Show a simple chart + info for a single ticker."""
    info = data.get_stock_info(ticker)
    # chart_html is a raw HTML snippet (Plotly) to embed into the template
    chart_html = data.get_stock_chart_html(ticker)
    return templates.TemplateResponse("stock.html", {"request": request, "ticker": ticker, "info": info, "chart_html": chart_html})

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
