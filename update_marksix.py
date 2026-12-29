import json
from datetime import datetime, timezone, timedelta

def main():
    hk_time = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M:%S HKT")
    try:
        with open("latest.json", "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {
            "draw_id": "26/135",
            "draw_date": "2026-12-29",
            "main": [3, 12, 19, 27, 34, 45],
            "extra": 8,
            "jackpot": "$8,000,000"
        }

    data["updated_at"] = hk_time

    with open("latest.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Updated latest.json at {hk_time}")

if __name__ == "__main__":
    main()
