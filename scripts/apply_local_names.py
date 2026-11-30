"""해외 일정 장소에 현지어 이름·주소(local_name, address) 채우기.

  python3 scripts/apply_local_names.py check          # 빠진 해외 장소 점검
  python3 scripts/apply_local_names.py push <secret>  # DB 반영 (임시 함수 kt_set_local(secret, rows) 필요)
"""
import json, sys, urllib.request, urllib.error
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "scripts/data"))
from local_names import L  # noqa: E402

snap = json.loads((R / "src/data/dbSnapshot.json").read_text(encoding="utf-8"))
dest = {t["id"]: t["destination_type"] for t in snap["trips"]}
stops = {(s["trip_id"], s["day_number"], s["position"]): s for s in snap["stops"]}

rows, bad = [], []
for tid, text in L.items():
    for line in text.strip().splitlines():
        k, local, addr = line.split("|")
        d, p = map(int, k.split("."))
        s = stops.get((tid, d, p))
        if not s:
            bad.append((tid, k)); continue
        rows.append({"trip_id": tid, "day_number": d, "position": p, "local_name": local, "address": addr})

done = {(r["trip_id"], r["day_number"], r["position"]) for r in rows}
missing = [f"{k[0]} {k[1]}.{k[2]} {s['title']}" for k, s in stops.items()
           if dest[k[0]] != "KR" and not s.get("local_name") and k not in done]

if sys.argv[1] == "check":
    print("rows", len(rows), "bad keys", bad)
    print("현지어 없는 해외 장소 (한국 공항 등):"); print("\n".join(missing))
elif sys.argv[1] == "push":
    c = json.loads((R / "src/data/supabaseConfig.json").read_text())
    req = urllib.request.Request(f"{c['url']}/rest/v1/rpc/kt_set_local", method="POST",
        data=json.dumps({"secret": sys.argv[2], "rows": rows}, ensure_ascii=False).encode(),
        headers={"apikey": c["anonKey"], "Authorization": f"Bearer {c['anonKey']}", "Content-Type": "application/json"})
    try:
        print("updated:", urllib.request.urlopen(req, timeout=60).read().decode())
    except urllib.error.HTTPError as e:
        print(e.code, e.read().decode()[:300])
