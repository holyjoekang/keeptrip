"""계림·양삭 사진 찾기 (Wikimedia Commons). 호출 수를 줄이고 Retry-After 를 지킨다.
  search <out.json>              제목 목록 (넓은 검색어)
  meta <titles.json> <out.json>  라이선스·저작자·썸네일 주소 (50개씩 한 번에)
"""
import json, re, sys, time, urllib.parse, urllib.request, urllib.error
UA = {"User-Agent": "KeepTripGuideBuilder/1.0 (travel itinerary app)"}
QS = ["Guilin", "Yangshuo", "桂林", "阳朔", "Incheon Airport Terminal 1", "Jeju Air 737", "Samgyeopsal", "Ssambap OR Jeyuk",
      "baeksuk", "haemultang", "guobaorou OR \"Dongbei cuisine\"", "hot pot beef China", "Chinese breakfast congee", "foot massage OR tuina"]
def api(p):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", **p})
    for _ in range(25):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))
            if "query" in d: return d
            print("응답:", str(d)[:200], flush=True); time.sleep(15)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(int(e.headers.get("Retry-After") or 20) + 1)
    raise SystemExit("rate limited")
strip = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h or "")).strip()
if sys.argv[1] == "search":
    out = {}
    for q in QS:
        big = q in QS[:4]
        r = api({"list": "search", "srsearch": f"filetype:bitmap {q}", "srnamespace": 6, "srlimit": 500 if big else 20, "srprop": "size"})
        out[q] = [x["title"] for x in r["query"]["search"]]
        json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=0); print(q, len(out[q]), flush=True); time.sleep(2)
else:
    ts = json.load(open(sys.argv[2])); out = {}
    for i in range(0, len(ts), 50):
        r = api({"titles": "|".join(ts[i:i+50]), "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 960,
                 "iiextmetadatafilter": "LicenseShortName|Artist|ImageDescription"})
        for p in r["query"]["pages"].values():
            if "imageinfo" not in p: continue
            ii = p["imageinfo"][0]; m = lambda k: strip(ii["extmetadata"].get(k, {}).get("value"))
            out[p["title"]] = {"thumb": ii.get("thumburl", ii["url"]), "page": ii["descriptionurl"], "w": ii["width"], "h": ii["height"],
                               "license": m("LicenseShortName"), "author": m("Artist")[:60], "desc": m("ImageDescription")[:140]}
        time.sleep(2)
    json.dump(out, open(sys.argv[3], "w"), ensure_ascii=False, indent=1); print("meta", len(out))
