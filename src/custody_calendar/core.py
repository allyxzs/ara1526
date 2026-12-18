"""Shared-custody calendar planner. Planning aid only, not legal advice."""
from datetime import date, timedelta
PATTERNS = ("alternating-weeks", "2-2-3", "weekends", "weekdays-a")
CYCLE_223 = ["A","A","B","B","A","A","A","B","B","A","A","B","B","B"]
def _home(pattern, start, day, offset):
    if pattern == "alternating-weeks":
        return "A" if (offset // 7) % 2 == 0 else "B"
    if pattern == "2-2-3":
        return CYCLE_223[offset % 14]
    if pattern == "weekends":
        return "B" if day.weekday() >= 5 else "A"
    return "B" if day.weekday() >= 4 else "A"  # weekdays-a: Mon-Thu A, Fri-Sun B
def compute(data):
    pattern = str(data.get("pattern", "2-2-3"))
    if pattern not in PATTERNS:
        raise ValueError("pattern must be one of " + ", ".join(PATTERNS))
    try:
        start = date.fromisoformat(str(data.get("startDate", "2026-12-21")))
    except ValueError:
        raise ValueError("startDate must be YYYY-MM-DD")
    days = int(data.get("days", 28))
    if days < 1 or days > 366:
        raise ValueError("days must be between 1 and 366")
    home_a = str(data.get("homeAName", "Home A")); home_b = str(data.get("homeBName", "Home B"))
    holiday_home = str(data.get("holidayHome", "B"))
    if holiday_home not in ("A", "B"):
        raise ValueError("holidayHome must be A or B")
    holidays = set()
    for raw in str(data.get("holidays", "")).split(","):
        raw = raw.strip()
        if raw:
            try: holidays.add(date.fromisoformat(raw))
            except ValueError: raise ValueError("holiday date must be YYYY-MM-DD: " + raw)
    entries = []
    for offset in range(days):
        day = start + timedelta(days=offset)
        home = holiday_home if day in holidays else _home(pattern, start, day, offset)
        entries.append({"date": day.isoformat(), "weekday": day.strftime("%a"),
                        "home": home, "homeName": home_a if home == "A" else home_b,
                        "holiday": day in holidays})
    nights_a = sum(1 for e in entries if e["home"] == "A"); nights_b = days - nights_a
    transitions = sum(1 for i in range(1, days) if entries[i]["home"] != entries[i-1]["home"])
    longest = run = 1
    for i in range(1, days):
        run = run + 1 if entries[i]["home"] == entries[i-1]["home"] else 1
        longest = max(longest, run)
    return {"input": data, "pattern": pattern, "startDate": start.isoformat(), "days": days,
            "homeAName": home_a, "homeBName": home_b, "nightsA": nights_a, "nightsB": nights_b,
            "shareAPct": round(100 * nights_a / days, 1), "shareBPct": round(100 * nights_b / days, 1),
            "transitions": transitions, "longestStretch": longest if days else 0,
            "holidaysPlaced": sum(1 for e in entries if e["holiday"]), "entries": entries,
            "bars": [{"label": "nightsA", "value": nights_a}, {"label": "nightsB", "value": nights_b},
                     {"label": "transitions", "value": transitions}, {"label": "longestStretch", "value": longest}],
            "notes": ["Planning aid only, not legal advice; follow the court order or written agreement."]}
def grafico_svg(result=None):
    r = result or compute({"pattern": "2-2-3", "startDate": "2026-12-21", "days": 28,
                           "homeAName": "Casa da Ana", "homeBName": "Casa do Bruno",
                           "holidays": "2026-12-25,2027-01-01", "holidayHome": "B"})
    bars = r["bars"]; mx = max([b["value"] for b in bars] + [1])
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {90 + len(bars) * 44}" font-family="sans-serif">'
           '<rect width="100%" height="100%" fill="#0b1220"/>'
           '<text x="24" y="38" fill="#eef2f7" font-size="20" font-weight="bold">ARA 1526 · Custody Calendar</text>']
    for i, b in enumerate(bars):
        y = 62 + i * 44; wdt = round(430 * b["value"] / mx)
        out.append(f'<text x="24" y="{y+16}" fill="#cbd5e1" font-size="13">{b["label"]}</text>'
                   f'<rect x="230" y="{y}" width="{wdt}" height="22" rx="7" fill="#c084fc"/>'
                   f'<text x="{240+wdt}" y="{y+16}" fill="#eef2f7" font-size="13">{b["value"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
