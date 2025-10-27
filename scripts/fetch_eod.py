import os, sys, time, datetime as dt
import pandas as pd
import requests as r

DATA_DIR = os.path.join(os.getcwd(), "data")
os.makedirs(DATA_DIR, exist_ok=True)

def fetch_with_retry(url, tries=3, backoff=10):
    for i in range(tries):
        resp = r.get(url, timeout=30)
        if resp.ok and len(resp.content) > 200:
            return resp
        time.sleep(backoff * (i+1))
    raise RuntimeError(f"Failed to fetch: {url}")

def write_csv(df, name):
    path = os.path.join(DATA_DIR, name)
    df.to_csv(path, index=False)
    print("Wrote", path)

def get_today_strings():
    # Use yesterday if run before official finalization; Lite weekly uses Friday run.
    today = dt.date.today()
    return today.strftime("%Y-%m-%d")

def fetch_bhavcopy():
    # Public NSE bhavcopy endpoint may vary; this is a placeholder pattern.
    # Replace with your working V1 endpoint if you already have it.
    # Expect columns: SYMBOL, DATE, OPEN, HIGH, LOW, CLOSE, VOLUME, PREV_CLOSE, TURNOVER
    url = "https://example.com/nse/bhavcopy_latest.csv"
    resp = fetch_with_retry(url)
    df = pd.read_csv(pd.compat.StringIO(resp.text))
    write_csv(df, "bhavcopy_latest.csv")

def fetch_deliverables():
    url = "https://example.com/nse/deliverables_latest.csv"
    resp = fetch_with_retry(url)
    df = pd.read_csv(pd.compat.StringIO(resp.text))
    write_csv(df, "deliverables_latest.csv")

def fetch_52w():
    url = "https://example.com/nse/52w_latest.csv"
    resp = fetch_with_retry(url)
    df = pd.read_csv(pd.compat.StringIO(resp.text))
    write_csv(df, "52w_latest.csv")

def fetch_bulk():
    url = "https://example.com/nse/bulk_latest.csv"
    resp = fetch_with_retry(url)
    df = pd.read_csv(pd.compat.StringIO(resp.text))
    write_csv(df, "bulk_latest.csv")

def fetch_block():
    url = "https://example.com/nse/block_latest.csv"
    resp = fetch_with_retry(url)
    df = pd.read_csv(pd.compat.StringIO(resp.text))
    write_csv(df, "block_latest.csv")

if __name__ == "__main__":
    # If you already have working V1 URLs, paste them in the functions above.
    # Otherwise, use your existing V1 fetcher module and just write to /data/*.csv
    fetch_bhavcopy()
    fetch_deliverables()
    fetch_52w()
    fetch_bulk()
    fetch_block()
