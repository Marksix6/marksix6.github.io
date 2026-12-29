import json
from datetime import datetime, timezone, timedelta

HKT = timezone(timedelta(hours=8))

def load_json(path, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def fetch_latest_draw():
    """
    TODO: 在這裡換成你合法取得的真實開獎 API 或數據源。
    回傳格式需包含：draw_id, draw_date, main (6個整數), extra (1個整數), jackpot
    """
    current = load_json("latest.json", {
        "draw_id": "26/135",
        "draw_date": "2026-12-29",
        "main": [3, 12, 19, 27, 34, 45],
        "extra": 8,
        "jackpot": "$8,000,000"
    })
    current["updated_at"] = datetime.now(HKT).strftime("%Y-%m-%d %H:%M:%S HKT")
    return current

def update_history(latest_draw, max_records=100):
    history = load_json("history.json", [])
    if not isinstance(history, list):
        history = []

    record = {
        "draw_id": latest_draw["draw_id"],
        "draw_date": latest_draw["draw_date"],
        "main": latest_draw["main"],
        "extra": latest_draw["extra"]
    }

    # 若期數未存在才插入最前面，避免重複
    existing_ids = {item.get("draw_id") for item in history}
    if record["draw_id"] not in existing_ids:
        history.insert(0, record)
        history = history[:max_records]
        save_json("history.json", history)
        print(f"Added {record['draw_id']} to history.json (total: {len(history)})")
    else:
        print(f"{record['draw_id']} already exists in history.json")

if __name__ == "__main__":
    latest = fetch_latest_draw()
    save_json("latest.json", latest)
    update_history(latest, max_records=100)
    print("Successfully updated latest.json and history.json:", latest["updated_at"])
