"""베스트셀러 패키지 20선 → KeepTrip 일정(TripData) 생성 · DB(rpc add_trip) 등록 · 스냅샷 갱신.

  python3 scripts/add_bestseller_packages.py build   # scripts/data/packages_seed.json 생성 (+ 대표 사진 검색)
  python3 scripts/add_bestseller_packages.py push    # 없는 일정만 DB 등록 (anon 키, add_trip)
  python3 scripts/add_bestseller_packages.py pull    # DB → src/data/dbSnapshot.json (anon REST)
"""
import json, sys, time, re, urllib.request, urllib.parse, urllib.error
from pathlib import Path

R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "scripts" / "data"))
import bestseller_packages as BP  # noqa: E402

SEED = R / "scripts/data/packages_seed.json"
CFG = json.loads((R / "src/data/supabaseConfig.json").read_text())
UA = {"User-Agent": "KeepTripBuilder/1.0 (travel itinerary app)"}

def photo(q):
    api = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "generator": "search", "gsrsearch": f"filetype:bitmap {q}", "gsrnamespace": 6, "gsrlimit": 10,
        "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 1280, "format": "json"})
    for a in range(3):
        try:
            pages = json.load(urllib.request.urlopen(urllib.request.Request(api, headers=UA), timeout=30)).get("query", {}).get("pages", {})
            for p in sorted(pages.values(), key=lambda p: p.get("index", 99)):
                ii = (p.get("imageinfo") or [{}])[0]
                lic = ii.get("extmetadata", {}).get("LicenseShortName", {}).get("value", "")
                if re.match(r"^(CC BY|CC0|Public domain|PD)", lic, re.I) and ii.get("width", 0) >= 1000 and ii["width"] > ii["height"] * 1.2:
                    return ii["thumburl"]
            return None
        except Exception:
            time.sleep(5 * (a + 1))
    return None

def stop(s, tid, d, j):
    f = s.split("|")
    out = {"id": f"{tid}-{d}-{j}", "time": f[0], "title": f[1]}
    if len(f) == 3:
        out["category"] = f[2]
    else:
        out["description"] = f[2]; out["category"] = f[3]
        if len(f) > 4:
            out["smartTip"] = f[4]
    return out

def build():
    old = {t["id"]: t for t in json.loads(SEED.read_text(encoding="utf-8"))} if SEED.exists() else {}
    trips = []
    for p in BP.P:
        c = BP.COMMON[p["common"]]
        tid = p["id"]
        days = []
        for n, (city, theme, hl, stops) in enumerate(p["days"], 1):
            days.append({"dayNumber": n, "date": f"{n}일차", "dayOfWeek": "", "city": city, "theme": theme,
                         "dayHighlights": hl, "stops": [stop(s, tid, n, j) for j, s in enumerate(stops)]})
        kw, doc = p["docent"]
        cand = [s for d in days for s in d["stops"] if kw.replace(" ", "") in s["title"].replace(" ", "")]
        cand.sort(key=lambda s: s.get("category") != "sightseeing")
        assert cand, (tid, kw)
        cand[0]["docent"] = doc; cand[0]["isRecommended"] = True
        hero = old.get(tid, {}).get("heroImage")
        if not hero and "--no-photo" not in sys.argv:
            hero = photo(p["photo"]); time.sleep(2)
        hero = hero.split("?")[0] if hero else None
        trips.append({
            "id": tid, "title": p["title"], "subtitle": f"{p['sub']} · 베스트셀러 패키지",
            "dateRange": "상시 출발 · 패키지", "durationText": p["dur"], "partyText": "패키지 단체 · 가이드 동행",
            "destinationType": p["dest"], "heroImage": hero, "defaultBudgetKrw": c["budget"],
            "sourceUrl": None, "keyRules": [{"tag": a, "title": b, "description": d} for a, b, d in c["rules"]],
            "checklist": [{"id": f"{tid}-c{i}", "tier": t, "category": cat, "title": ti, "description": de, "completed": False}
                          for i, (t, cat, ti, de) in enumerate(c["check"])],
            "days": days})
        print(tid, len(days), "days", sum(len(d["stops"]) for d in days), "stops", "photo" if hero else "no-photo")
    SEED.write_text(json.dumps(trips, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("seed:", len(trips))

def rest(path, body=None, method=None):
    req = urllib.request.Request(f"{CFG['url']}/rest/v1/{path}", method=method or ("POST" if body is not None else "GET"),
        data=None if body is None else json.dumps(body, ensure_ascii=False).encode(),
        headers={"apikey": CFG["anonKey"], "Authorization": f"Bearer {CFG['anonKey']}", "Content-Type": "application/json", **UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            t = r.read().decode(); return json.loads(t) if t else None
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{path} → {e.code}: {e.read().decode()[:300]}")

def push():
    have = {t["id"] for t in rest("trips?select=id")}
    for t in reversed(json.loads(SEED.read_text(encoding="utf-8"))):  # add_trip은 맨 앞에 넣으므로 역순
        if t["id"] in have:
            print("skip", t["id"]); continue
        print("add", rest("rpc/add_trip", {"t": t}))

def pull():
    q = {"trips": "trips?select=*&order=sort_order", "days": "trip_days?select=*&order=trip_id,day_number",
         "stops": "trip_stops?select=*&order=trip_id,day_number,position", "checklist": "checklist_items?select=*&order=trip_id,position",
         "guides": "spot_guides?select=*", "packingGroups": "packing_groups?select=*&order=trip_id,position",
         "packingItems": "packing_items?select=*&order=group_id,position,id"}
    snap = {k: rest(v) for k, v in q.items()}
    (R / "src/data/dbSnapshot.json").write_text(json.dumps(snap, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("pull ok:", {k: len(v) for k, v in snap.items()})

if __name__ == "__main__":
    {"build": build, "push": push, "pull": pull}.get(sys.argv[1], lambda: None)()

def photos_local():
    """대표 사진을 public/packages/<id>.jpg 로 저장(500px)하고 heroImage 를 앱 내부 경로로."""
    out = R / "public/packages"; out.mkdir(parents=True, exist_ok=True)
    trips = json.loads(SEED.read_text(encoding="utf-8"))
    for t in trips:
        f = out / f"{t['id']}.jpg"
        src = t.get("heroSource") or t["heroImage"]
        if src and src.startswith("http") and not f.exists():
            url = re.sub(r"/\d+px-", "/500px-", src)
            for a in range(4):
                try:
                    f.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()); break
                except Exception as e:
                    print("retry", t["id"], e); time.sleep(5 * (a + 1))
            time.sleep(1.5)
        if f.exists():
            t["heroSource"] = src
            t["heroImage"] = f"packages/{t['id']}.jpg"
        print(t["id"], f.exists() and f.stat().st_size)
    SEED.write_text(json.dumps(trips, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

def update_db_photos():
    """DB trips.hero_image 를 앱 내부 경로로 바꾸는 SQL 출력 (Supabase SQL 편집기/MCP 로 실행)."""
    trips = json.loads(SEED.read_text(encoding="utf-8"))
    print("update trips t set hero_image = v.h from (values " + ",".join(f"('{t['id']}','{t['heroImage']}')" for t in trips) + ") v(id,h) where t.id = v.id;")

if __name__ == "__main__" and sys.argv[1] in ("photos", "photosql"):
    {"photos": photos_local, "photosql": update_db_photos}[sys.argv[1]]()
