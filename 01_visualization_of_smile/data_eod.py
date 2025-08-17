# eod_download.py
import os
import json
import pandas as pd
from pathlib import Path
from eod import EodHistoricalData  # pip install eod

# === CONFIG SIMPLE ===
API_KEY = os.environ.get("API_KEY")  # export API_EOD="ta_clef_api"
SYMBOL = "AAPL.US"                   # ex: "BNP.PA", "MSFT.US"
START = "2025-01-01"                 # bornes facultatives pour l'historique
END   = "2025-08-15"

# Dossier de sortie
OUT_DIR = Path("data") / SYMBOL
OUT_DIR.mkdir(parents=True, exist_ok=True)

if not API_KEY:
    raise SystemExit("❌ API_EOD non définie. Fais:  export API_EOD='ta_clef_api'")

client = EodHistoricalData(API_KEY)  # SDK 'eod' (unofficial)  # PyPI doc

def save_json_csv(obj, stem: str):
    """Sauvegarde un objet (list/dict/DataFrame) en JSON + CSV."""
    # JSON
    with open(OUT_DIR / f"{stem}.json", "w") as f:
        json.dump(obj, f, indent=2)
    # CSV
    if isinstance(obj, pd.DataFrame):
        df = obj
    else:
        df = pd.DataFrame(obj)
    df.to_csv(OUT_DIR / f"{stem}.csv", index=False)
    return df

def download_history(symbol: str, start: str | None = None, end: str | None = None):
    """Historique EOD (daily) via get_prices_eod."""
    # Doc PyPI: get_prices_eod(symbol, period='d', order='a', from_='YYYY-MM-DD', to='YYYY-MM-DD')
    data = client.get_prices_eod(symbol, period="d", order="a",
                                 from_=start, to=end)  # renvoie une liste de dicts
    df = save_json_csv(data, "history")
    print(f"✅ Historique: {symbol} → {OUT_DIR/'history.csv'} ; {OUT_DIR/'history.json'}")
    return df



if __name__ == "__main__":
    download_history(SYMBOL, START, END)
