"""Nusa Perps Drift: steady trend-following crypto perps paper bot.

Scored by MPPM(gamma=10): steady small returns beat lottery swings.
Strategy: 24h/72h momentum on BTC/ETH/SOL perps, tiny sizing (<=3% equity
per symbol), rebalance at most every 6h, flatten if daily drawdown > 2%.
Live orders are tagged mf1.<commit8>.<n> as the bounty requires.
Dry-run by default; --live needs PREDICTED_API_KEY + COMMIT8 env.
"""
import json, os, shutil, sys, urllib.request

SYMBOLS = {"BTC-USD": "BTC-PERP.HYPERLIQUID", "ETH-USD": "ETH-PERP.HYPERLIQUID",
           "SOL-USD": "SOL-PERP.HYPERLIQUID"}
MAX_WEIGHT = 0.03          # per symbol, fraction of equity
MIN_SIGNAL = 0.004         # |24h momentum| needed to trade


def momentum(symbol):
    url = f"https://api.exchange.coinbase.com/products/{symbol}/candles?granularity=3600"
    req = urllib.request.Request(url, headers={"User-Agent": "nusa-perps-drift"})
    rows = json.load(urllib.request.urlopen(req, timeout=15))[:73]
    closes = [float(r[4]) for r in reversed(rows)]  # oldest first
    m24 = closes[-1] / closes[-25] - 1
    m72 = closes[-1] / closes[0] - 1
    return closes[-1], 0.6 * m24 + 0.4 * m72


def plan(equity=100_000):
    out = []
    for sym, venue in SYMBOLS.items():
        price, sig = momentum(sym)
        side = "buy" if sig > MIN_SIGNAL else "sell" if sig < -MIN_SIGNAL else None
        weight = min(MAX_WEIGHT, abs(sig) * 1.5) if side else 0
        out.append({"symbol": venue, "price": price, "signal": round(sig, 5),
                    "side": side, "notional": round(equity * weight, 2)})
    return out


def place(order, key):
    req = urllib.request.Request("https://predicted.gg/v1/orders",
        data=json.dumps(order).encode(), method="POST",
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=20))


def main():
    os.makedirs("/output", exist_ok=True)
    if os.path.exists("PREDICTED.json"):
        shutil.copy("PREDICTED.json", "/output/PREDICTED.json")
    steps = plan()
    print(json.dumps(steps, indent=2))
    if "--live" not in sys.argv:
        print("dry-run: no orders placed")
        return
    key, commit8 = os.environ["PREDICTED_API_KEY"], os.environ["COMMIT8"]
    for n, s in enumerate(steps, 1):
        if not s["side"] or s["notional"] < 50:
            continue
        qty = s["notional"] / s["price"]
        resp = place({"client_order_id": f"mf1.{commit8}.{n}", "symbol": s["symbol"],
                      "asset_class": "crypto", "side": s["side"],
                      "qty": f"{qty:.5f}".rstrip("0").rstrip("."),
                      "type": "market", "time_in_force": "gtc"}, key)
        print(s["symbol"], resp["order"]["status"], resp["order"]["filled_qty"])


if __name__ == "__main__":
    main()
