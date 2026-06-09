import json
import sys
import urllib.error
import urllib.request
from datetime import datetime

API_URL = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL"

CURRENCY_KEYS = {
    "USDBRL": "Dólar Americano",
    "EURBRL": "Euro",
    "BTCBRL": "Bitcoin",
}

ALERT_THRESHOLD = 1.0


def fetch_quotes() -> dict:
    try:
        with urllib.request.urlopen(API_URL, timeout=10) as response:
            raw = response.read().decode("utf-8")
            return json.loads(raw)
    except urllib.error.URLError as e:
        print(f"\n[erro] Não foi possível conectar à API: {e.reason}")
        sys.exit(1)
    except json.JSONDecodeError:
        print("\n[erro] Resposta da API em formato inesperado.")
        sys.exit(1)


def parse_quote(raw_quote: dict) -> dict:
    return {
        "name": raw_quote["name"].split("/")[0].strip(),
        "bid": float(raw_quote["bid"]),
        "ask": float(raw_quote["ask"]),
        "high": float(raw_quote["high"]),
        "low": float(raw_quote["low"]),
        "pct_change": float(raw_quote["pctChange"]),
        "updated_at": raw_quote["create_date"],
    }


def build_alert(pct_change: float) -> str:
    if pct_change > ALERT_THRESHOLD:
        return f"ALTA  (+{pct_change:.2f}%)"
    if pct_change < -ALERT_THRESHOLD:
        return f"QUEDA ({pct_change:.2f}%)"
    return f"ESTÁVEL ({pct_change:+.2f}%)"


def format_currency_value(value: float, code: str) -> str:
    if code == "BTCBRL":
        return f"R$ {value:>14,.2f}"
    return f"R$ {value:>8,.4f}"


def print_panel(quotes: dict, fetched_at: str) -> None:
    separator = "=" * 62
    divider = "-" * 62

    print(f"\n{separator}")
    print(f"  MONITOR DE COTAÇÕES          Consulta: {fetched_at}")
    print(separator)
    print(f"  {'MOEDA':<22} {'COMPRA':>16}   {'ALERTA'}")
    print(divider)

    for code, data in quotes.items():
        name = data["name"]
        bid_fmt = format_currency_value(data["bid"], code)
        alert = build_alert(data["pct_change"])
        print(f"  {name:<22} {bid_fmt}   {alert}")

    print(divider)
    print(f"  Máx/Mín do dia:")

    for code, data in quotes.items():
        name = data["name"]
        high_fmt = format_currency_value(data["high"], code)
        low_fmt = format_currency_value(data["low"], code)
        print(f"  {name:<22} H: {high_fmt}  L: {low_fmt}")

    print(f"{separator}\n")


def main() -> None:
    fetched_at = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    print("Buscando cotações...", end=" ", flush=True)
    raw_data = fetch_quotes()
    print("OK")

    quotes = {
        code: parse_quote(raw_data[code])
        for code in CURRENCY_KEYS
        if code in raw_data
    }

    print_panel(quotes, fetched_at)


if __name__ == "__main__":
    main()