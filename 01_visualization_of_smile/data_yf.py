# yahoo_download.py
import json
import pandas as pd
from pathlib import Path
import yfinance as yf   # pip install yfinance

# === CONFIG SIMPLE ===
SYMBOL = "AAPL"   # Exemple : "AAPL", "MSFT", "BNP.PA"...
START = "2024-01-01"
END   = "2024-12-31"

# Dossier de sortie
OUT_DIR = Path("data") / SYMBOL
OUT_DIR.mkdir(parents=True, exist_ok=True)


def save_json_csv(obj, stem: str):
    """Sauvegarde un DataFrame ou dict en CSV + JSON."""
    if isinstance(obj, pd.DataFrame):
        df = obj
        df.to_csv(OUT_DIR / f"{stem}.csv", index=False)
        df.to_json(OUT_DIR / f"{stem}.json", orient="records", indent=2)
    else:
        with open(OUT_DIR / f"{stem}.json", "w") as f:
            json.dump(obj, f, indent=2)
        pd.DataFrame(obj).to_csv(OUT_DIR / f"{stem}.csv", index=False)


def download_history(symbol: str, start: str, end: str):
    """Historique daily avec Yahoo Finance."""
    ticker = yf.Ticker(symbol)
    df = ticker.history(start=start, end=end, interval="1d")
    df.reset_index(inplace=True)
    save_json_csv(df, "history")
    print(f"✅ Historique sauvegardé ({len(df)} lignes)")
    return df


def download_options_chain(symbol: str):
    """Chaîne d’options (toutes maturités) avec Yahoo Finance."""
    ticker = yf.Ticker(symbol)
    expiries = ticker.options  # liste des maturités disponibles
    all_contracts = []

    for exp in expiries:
        chain = ticker.option_chain(exp)
        # Deux DataFrames: calls et puts
        for typ, df in {"CALL": chain.calls, "PUT": chain.puts}.items():
            df = df.copy()
            df["type"] = typ
            df["expirationDate"] = exp
            all_contracts.append(df)

    if all_contracts:
        df_all = pd.concat(all_contracts, ignore_index=True)
        save_json_csv(df_all, "options")
        print(f"✅ Options chain sauvegardée ({len(df_all)} contrats, {len(expiries)} maturités)")
        return df_all
    else:
        print("⚠️ Aucune donnée d’options trouvée")
        return pd.DataFrame()


if __name__ == "__main__":
    download_history(SYMBOL, START, END)
    download_options_chain(SYMBOL)
