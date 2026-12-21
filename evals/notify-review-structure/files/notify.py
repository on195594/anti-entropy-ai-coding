import json
import os
import time

import requests

THRESHOLD = 0.05
SYMBOLS = ["600519", "000858", "300750"]


def run():
    token = os.environ["TG_TOKEN"]
    chat_id = os.environ["TG_CHAT"]
    lines = []
    for sym in SYMBOLS:
        resp = requests.get(f"https://quote.example.com/daily/{sym}?days=21", timeout=10)
        resp.raise_for_status()
        bars = resp.json()["bars"]
        closes = [b["close"] for b in bars]
        if len(closes) < 21:
            continue
        ma20 = sum(closes[-21:-1]) / 20
        last = closes[-1]
        change = (last - closes[-2]) / closes[-2]
        if last > ma20 and change > THRESHOLD:
            lines.append(f"{sym} 放量突破 MA20：收盘 {last:.2f}，涨幅 {change:.1%}")
        elif last < ma20 and change < -0.05:
            lines.append(f"{sym} 跌破 MA20：收盘 {last:.2f}，跌幅 {change:.1%}")
    if not lines:
        return
    text = "今日信号\n" + "\n".join(lines)
    for attempt in range(3):
        r = requests.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            data={"chat_id": chat_id, "text": text},
            timeout=10,
        )
        if r.ok:
            break
        time.sleep(2 ** attempt)


if __name__ == "__main__":
    run()
