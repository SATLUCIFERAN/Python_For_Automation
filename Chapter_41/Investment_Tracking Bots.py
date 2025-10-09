# ======================================================================
# CHAPTER 9: Investment Tracking Bot (investment_bot.py)
# LIBRARIES NEEDED: pip install pandas yfinance plotly numpy
# ======================================================================
import pandas as pd
import plotly.express as px
import numpy as np
from pathlib import Path
import yfinance as yf          # <- leave commented if you want mock fallback
import requests

# 1) Portfolio (single source of truth)
PORTFOLIO_HOLDINGS = {
    "TSLA":  (50, 250.00),
    "MSFT":  (120, 150.50),
    "GOOGL": (30, 95.00),
    "BTC-USD": (0.5, 30000.00),
    "GME":   (100, 4.20)
}

# 2) Data hunter (minimal tweaks)
def fetch_market_data(portfolio_tickers):
    """
    Fetch real-time and historical prices via yfinance.
    Falls back to mock data if yfinance is unavailable.
    """
    try:
        yf = __import__('yfinance')
    except ImportError:
        print("ERROR: yfinance not installed or imported. Using mock data.")
        CURRENT_PRICES = {
            "TSLA": 280.50, "MSFT": 145.20, "GOOGL": 105.75,
            "BTC-USD": 32500.00, "GME": 3.90
        }
        data = {
            'Date': pd.to_datetime(['2025-09-29','2025-09-30','2025-10-01','2025-10-02','2025-10-03']),
            "TSLA":[240,245,255,265,280.5],
            "MSFT":[155,152,151,148,145.2],
            "GOOGL":[90,95,98,102,105.75],
            "BTC-USD":[30000,30500,31000,32000,32500],
            "GME":[4.00,4.10,4.05,3.95,3.90]
        }
        HISTORICAL_PRICES = pd.DataFrame(data).set_index('Date')
        return CURRENT_PRICES, HISTORICAL_PRICES

    # --- minimal real-world robustness ---
    tickers = list(portfolio_tickers.keys())
    hist = yf.download(tickers, period="6mo", auto_adjust=True, progress=False)['Close']
    # business days and forward-fill to remove weekend/holiday gaps
    hist = hist.asfreq("B").ffill()
    # snapshot from the last valid prices
    current_prices = hist.iloc[-1].to_dict()
    return current_prices, hist

# 3) Snapshot (unchanged except NaN-safe math already present)

def generate_snapshot_report(portfolio, prices):
    results = []
    for ticker, (shares, avg_cost) in portfolio.items():
        current_price = prices.get(ticker, 0.0)
        if pd.isna(current_price):
            total_invested = shares * avg_cost
            current_market_value = np.nan
            p_l = np.nan
            p_l_percent = np.nan

        else:
            total_invested = shares * avg_cost
            current_market_value = shares * current_price
            p_l = current_market_value - total_invested
            p_l_percent = (p_l / total_invested) * 100 if total_invested != 0 else 0
        results.append({
            "Ticker": ticker, "Shares": shares, "Avg Cost": avg_cost,
            "Current Price": current_price, "Invested Value": total_invested,
            "Market Value": current_market_value, "P&L": p_l, "P&L %": p_l_percent
        })

    df = pd.DataFrame(results)
    total_invested = df['Invested Value'].sum()
    total_market_value = np.nansum(df['Market Value'])
    overall_pl = total_market_value - total_invested
    overall_pl_percent =\
    (overall_pl / total_invested) * 100 if total_invested != 0 else 0
    return df, total_invested, total_market_value, overall_pl, overall_pl_percent

# 4) Historical portfolio value (unchanged)
def calculate_historical_value(historical_df, portfolio):
    daily = historical_df.copy()
    for ticker, (shares, _) in portfolio.items():
        daily[f'{ticker}_Value'] = daily.get(ticker, pd.Series(index=daily.index)) * shares
    value_cols = [c for c in daily.columns if c.endswith('_Value')]
    daily['Total_Portfolio_Value'] = daily[value_cols].sum(axis=1)
    return daily

# 5) Visualization (small tweak: save to ./reports)
def create_interactive_chart(historical_value_df, break_even_value, out_dir="reports"):
    fig = px.line(historical_value_df.reset_index(), x='Date', y='Total_Portfolio_Value',
                  title='Total Portfolio Performance Over Time', template='plotly_dark')
    fig.add_hline(y=break_even_value, line_dash="dash",
                  annotation_text=f"Total Invested (${break_even_value:,.2f})",
                  annotation_position="bottom right", line_color="red")
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    path = out / "My_Financial_Dashboard.html"
    fig.write_html(str(path), auto_open=True)
    print("Saved:", path.resolve())
    return path

# --- main ---
if __name__ == "__main__":
    current_prices, historical_prices_df = fetch_market_data(PORTFOLIO_HOLDINGS)
    snapshot_df, total_invested, total_market_value, overall_pl, overall_pl_percent = \
        generate_snapshot_report(PORTFOLIO_HOLDINGS, current_prices)

    # pretty print with NaN-friendly formatter
    def fmt(x, pct=False):
        if pd.isna(x): return '---'
        return f"{x:,.2f}%" if pct else f"${x:,.2f}"
    view = snapshot_df.copy()
    for c in ['Avg Cost','Current Price','P&L']: view[c] = view[c].apply(fmt)
    view['P&L %'] = view['P&L %'].apply(lambda x: fmt(x, pct=True))

    print("=========================================================")
    print("Investment Tracking Bot: Real-Time Snapshot")
    print("=========================================================")
    print(view.drop(columns=['Invested Value','Market Value']).to_markdown(index=False))
    print(f"\nTotal Invested: ${total_invested:,.2f} | "
          f"Market Value: ${total_market_value:,.2f} | "
          f"P&L: ${overall_pl:,.2f} ({overall_pl_percent:,.2f}%)")

    historical_value_df = calculate_historical_value(historical_prices_df, PORTFOLIO_HOLDINGS)
    create_interactive_chart(historical_value_df, total_invested)
