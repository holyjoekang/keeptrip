"""말레이시아 일정(trip-malaysia-2026) 장소 안내: 사진(위키미디어 공용) + 한글 요약 → spot_guides, trip_stops.guide_id.
사용: python3 scripts/add_malaysia_guides.py > /tmp/my_guides.sql  (DB에서 실행 후 스냅샷 갱신)
사진은 upload.wikimedia.org 원본 주소를 그대로 씁니다(960px 썸네일). 출처 페이지는 사진 아래 링크로 열립니다.
"""
import hashlib, json, sys, urllib.parse
from pathlib import Path

R = Path(__file__).resolve().parent.parent
TRIP = "trip-malaysia-2026"


def P(file, width, author=None):
    """Commons 파일 이름 → 960px 썸네일 주소(원본이 960보다 작으면 원본)."""
    name = file.replace(" ", "_")
    h = hashlib.md5(name.encode("utf-8")).hexdigest()
    q = urllib.parse.quote(name)
    src = (f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/960px-{q}" if width > 960
           else f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}")
    return {"src": src, "page": f"https://commons.wikimedia.org/wiki/File:{q}",
            "credit": f"{author} · Wikimedia Commons" if author else "Wikimedia Commons"}


W = lambda label, url: {"label": label, "url": url}

PH = {
    "klia": [P("Kuala Lumpur International Airport Terminal 2 (KLIA2).jpg", 2272, "Zhou Guanhuai"),
             P("KLIA2 self-check-in terminals 2016 September.jpg", 3840, "Morio")],
    "quill": [P("Downtown Kuala Lumpur seen from Quill Residences.jpg", 1200),
              P("Quill City Mall.jpg", 2816, "Chongkian")],
    "montkiara": [P("Skyline of Mont Kiara, Kuala Lumpur.jpg", 4608, "Azreey"),
                  P("Skyline of Mont' Kiara, Feb 2022.jpg", 3539, "LegendaryLim")],
    "merdeka": [P("Sultan Abdul Samad Building and Merdeka Square, Kuala Lumpur.jpg", 6000, "Khairil Yusof"),
                P("Sultan Abdul Samad Building (18972189832).jpg", 5520, "Jorge Láscar")],
    "central": [P("Central Market 6 June 2014.JPG", 4000, "Bearsmalaysia"),
                P("Pasar Seni (Central Market) interior, Kuala Lumpur 20231114 104129.jpg", 3264, "Wiki Farazi")],
    "guandi": [P("Guan Di Temple KL (2022-05).jpg", 4032, "Chainwit."),
               P("Guan Di Temple - Kuala Lumpur (17856888783) (2).jpg", 3872)],
    "petaling": [P("Petaling Street, Kuala Lumpur, 24 March 2019.jpg", 5214, "Alexey Komarov"),
                 P("Petaling Street, Kuala Lumpur 01.jpg", 3872, "IQRemix")],
    "durian": [P("Durian.jpg", 4032, "Kalaiarasy"), P("D197 - Durian.jpg", 858, "Royleeyy")],
    "m118": [P("The Merdeka 118 alongside the KL Tower on its right.jpg", 4624, "Sam Hidayat"),
             P("Merdeka 118 in May of 2022.jpg", 3024, "LegendaryLim")],
    "bintang": [P("Downtown Kuala Lumpur at Night (49125936143).jpg", 6150, "Will Simmonds")],
    "alor": [P("Jalan Alor Kuala Lumpur.jpg", 4462), P("Jalan Alor - Kuala Lumpur.jpg", 3872),
             P("KL-Jalan Alor.JPG", 1280, "Azreey")],
    "batu": [P("Batu Caves - entrée de la grotte principale.jpg", 1600, "Patrice78500"),
             P("Batu Caves. Kuala Lumpur, Malaysia. (20876168172).jpg", 2369),
             P("INSIDE OF BATU CAVES.jpg", 1620)],
    "iamm": [P("Islamic Arts Museum Malaysia (18979403491).jpg", 5520), P("Islamic Arts Museum Malaysia.JPG", 1984, "Chongkian"),
             P("Kuala Lumpur Malaysia National-Mosque-03.jpg", 4272, "CEphoto, Uwe Aranas"),
             P("Malaysia - Kuala Lumpur National Mosque 1.JPG", 1024, "Khalzuri")],
    "botani": [P("KL Perdana Botanical Garden 2.jpg", 4896, "RivieraBarnes"),
               P("Taman Botani Perdana Kuala Lumpur 1.jpg", 4160, "Renek78")],
    "petronas": [P("Petronas twin towers at night.jpg", 2560, "Bruce Poon"),
                 P("Petronas Towers at Night - from the base upwards.jpg", 2848),
                 P("Petronas Towers at night from Roofino Sky Dining.jpg", 1773, "Slyronit")],
    "szb": [P("Cmglee Subang airport Skypark terminal.jpg", 4800, "Cmglee"),
            P("Sultan Abdul Aziz Shah Airport.jpg", 3264, "Amy00")],
    "pen": [P("Cmglee Penang airport and second bridge (cropped).jpg", 4928, "Cmglee"),
            P("Penang Bridge (27277914403).jpg", 2634, "Christopher Harriot")],
    "bkt": [P("Restoran Seng Huat Bak Kut Teh (211027).jpg", 8000, "*angys*"), P("Klang BakKutTeh.JPG", 800, "Jpatokal")],
    "eando": [P("Eastern & Oriental Hotel - Penang.jpg", 5928, "Graystravels")],
    "georgetown": [P("George Town, Penang city centre.jpg", 6076)],
    "esplanade": [P("Fort Cornwallis, Penang (I).jpg", 6082), P("Penang Fort Cornwallis (1).jpg", 1152)],
    "omelette": [P("Oyster omelette.jpg", 1417, "Chensiyuan")],
    "chew": [P("Chew Jetty, Georgetown, Penang, Malaysia (5257794500).jpg", 3888, "yeowatzup"),
             P("Buildings and walkway on Chew Jetty at George Town, Penang - 53830275719.jpg", 3839, "philip.mallis")],
    "nyonya": [P("Restaurant serving Baba-Nyonya cuisine (Penang).jpg", 1600, "Htgoon"),
               P("Nyonya Kuih in Different Colour.jpg", 3648, "Yun Huang Yong")],
    "ice": [P("Ais kacang.jpg", 1536)],
    "dimsum": [P("Dim Sum Trang.jpg", 4160, "Ahoerstemeier"), P("Dim sum.jpg", 3920, "ProjectManhattan")],
    "floating": [P("Low tide at Tanjong Bungah Mosque-1 (24240940836).jpg", 2130),
                 P("Tanjong Bungah Floating Mosque-1 (31978943185).jpg", 1431)],
    "ferringhi": [P("33 Batu Ferringhi beach, Penang, Malaysia.jpg", 4272, "Marek Ślusarczyk (Tupungato)"),
                  P("Sunset over the beach at Batu Ferringhi, Penang - 53830370139.jpg", 4032, "philip.mallis")],
    "hill": [P("Penang Hill Bukit Bendera.JPG", 2816, "Midori"), P("Penang Hill Funicular Railway - panoramio.jpg", 2400, "Richard Horvath")],
    "keklok": [P("Kek Lok Si, A Grand Temple located Penang.jpg", 5184, "Natalie.Thoo"),
               P("Penang Malaysia Kek-Lok-Si-Temple-18.jpg", 5390, "CEphoto, Uwe Aranas"),
               P("Penang Malaysia Kek-Lok-Si-Temple-21.jpg", 5200, "CEphoto, Uwe Aranas")],
    "india": [P("Little India, Penang 1.jpg", 4160, "Renek78"), P("Little India, Penang - Malaysia (4835026366).jpg", 1024, "Khalzuri Yazid")],
    "hokkien": [P("Hokkienmee.JPG", 1600, "Chensiyuan"), P("Hae mee prawn noodle sg.JPG", 3264, "Chensiyuan")],
    "nasilemak": [P("Nasi lemak.jpg", 2048), P("NasiLemak.JPG", 1600, "David (Kcdtsg)")],
    "kwaichai": [P("Kwai Chai Hong 4.jpg", 3976, "Slleong"), P("Kwai Chai Hong, Kuala Lumpur in May 2020 01.jpg", 2250, "Renek78")],
    "seoul": [P("Songpagu from South end of Jamsil Bridge.jpg", 4928)],
}


def snapshot_icn_photos():
    snap = json.loads((R / "src/data/dbSnapshot.json").read_text(encoding="utf-8"))
    return next(g["photos"] for g in snap["guides"] if g["id"] == "icn-t1")


def G(name, local, address, summary, info=(), good=(), caution=(), sources=(), photos=(), note=None):
    return dict(name=name, local_name=local, address=address, summary=summary,
                info=[{"label": a, "value": b} for a, b in info], good=list(good), caution=list(caution),
                sources=list(sources), photos=list(photos), photo_note=note)


WK = lambda t: W(f"Wikipedia · {t}", "https://en.wikipedia.org/wiki/" + t.replace(" ", "_"))
GT = "George Town, Pulau Pinang"

GUIDES = {
    "my-icn": G("인천국제공항", "인천국제공항", "인천광역시 중구 공항로 272",
                "출국·귀국 공항. 출발 2~3시간 전 도착을 권장하며, 탑승 터미널(T1·T2)은 항공권에서 먼저 확인합니다.",
                [("이번 여행", "10/6 08:15 출발 · 10/13 07:00 도착"), ("귀가", "공항버스로 약 2시간")],
                ["공항철도·공항버스 모두 연결"], ["보조배터리는 위탁 불가, 기내 휴대만"], [], snapshot_icn_photos()),
    "my-klia": G("쿠알라룸푸르 국제공항 (KLIA · klia2)", "Lapangan Terbang Antarabangsa Kuala Lumpur", "KLIA, 64000 Sepang, Selangor",
                 "말레이시아의 관문 공항으로 제1터미널(KLIA)과 제2터미널(klia2)로 나뉩니다. 시내까지는 KLIA 익스프레스 열차나 그랩으로 이동합니다.",
                 [("이번 여행", "10/6 14:45 도착 · 10/12 22:52 Q8 게이트 · 23:30 출발"),
                  ("시내 이동", "KLIA 익스프레스(KL Sentral까지 약 30분) · 그랩 약 1시간")],
                 ["입국 전 디지털 입국카드(MDAC) 등록 시 심사가 빠름"],
                 ["Q 게이트는 klia2(제2터미널) · 터미널을 꼭 확인", "밤 비행기면 출발 3시간 전 도착 권장"],
                 [WK("Kuala Lumpur International Airport")], PH["klia"]),
    "my-quill": G("Quill Residence KLCC Suites City Home", "Quill Residence KLCC Suites City Home",
                  "Quill Residence KLCC Suites City Home, 1018 Jalan Sultan Ismail, 50250 Kuala Lumpur",
                  "잘란 술탄 이스마일의 서비스 레지던스. 아래층이 Quill City Mall이고 메단 투안쿠 모노레일역과 이어져 이동이 편합니다. 처음 3박 숙소.",
                  [("숙박", "10/6 – 10/9 (3박)"), ("교통", "메단 투안쿠(Medan Tuanku) 모노레일역 바로 옆"),
                   ("택시 기사에게", "“Quill City Mall 옆 Quill Residence”")],
                  ["인피니티 풀에서 매일 아침 수영", "몰 안에 마트·식당"],
                  ["그랩 하차 위치는 레지던스 로비 입구로 지정"], [], PH["quill"], "숙소에서 본 시내 · 아래층 Quill City Mall"),
    "my-montkiara": G("몽키아라 (Mont Kiara)", "Mont Kiara", "Mont Kiara, 50480 Kuala Lumpur",
                      "KL 북서쪽 고층 주거지. 외국인과 한국인이 많이 살아 한식당·한국 마트가 모여 있습니다. 친구 부부가 사는 동네.",
                      [("이번 여행", "10/6 친구 집 저녁 · 10/11–12 Hyatt House 1박 · 아침 산책"),
                       ("주요 몰", "Sunway 163 Mall · Publika")],
                      ["밤에도 조명이 밝은 산책로", "163몰에 한식당·카페"], ["시내(KLCC)까지 그랩 20~40분, 퇴근 시간 정체"],
                      [WK("Mont Kiara")], PH["montkiara"]),
    "my-hyatt": G("Hyatt House Kuala Lumpur, Mont Kiara", "Hyatt House Kuala Lumpur, Mont Kiara",
                  "1 Jalan Kiara, Mont Kiara, 50480 Kuala Lumpur",
                  "몽키아라 중심의 레지던스형 호텔. 페낭에서 돌아와 마지막 1박을 묵은 곳으로, Sunway 163 Mall과 가깝습니다.",
                  [("숙박", "10/11 – 10/12 (1박)")], ["친구 집·163몰과 가까움"], ["다음 날 밤 비행기면 짐 보관 요청"],
                  [], PH["montkiara"], "몽키아라 풍경"),
    "my-merdeka": G("메르데카 광장 · 술탄 압둘 사마드 빌딩", "Dataran Merdeka", "Jalan Raja, 50050 Kuala Lumpur",
                    "1957년 8월 31일 영국 국기를 내리고 말레이 국기를 처음 올린 독립의 광장. 맞은편 술탄 압둘 사마드 빌딩(1897)은 무어 양식 시계탑이 상징입니다.",
                    [("이름 뜻", "Merdeka = 독립 · Dataran = 광장"), ("추천 시간", "햇빛이 약한 오전 또는 조명이 켜지는 저녁")],
                    ["세계에서 손꼽히게 높은 국기 게양대", "센트럴 마켓·차이나타운까지 걸어서 이동"],
                    ["한낮엔 그늘이 거의 없음 · 물·모자"], [WK("Merdeka Square, Kuala Lumpur"), WK("Sultan Abdul Samad Building")], PH["merdeka"]),
    "my-central": G("센트럴 마켓 (Pasar Seni)", "Pasar Seni (Central Market)", "Jalan Hang Kasturi, 50050 Kuala Lumpur",
                    "1888년 재래시장으로 시작해 1937년 아르데코 건물로 다시 지은 공예·기념품 시장. 바틱, 말레이 무늬 소품, 간식 가게가 모여 있습니다.",
                    [("쇼핑", "아내가 말레이 무늬 가방 25링깃에 구매"), ("교통", "LRT·MRT 파사르 세니(Pasar Seni)역")],
                    ["에어컨이 나와 더위 피하기 좋음", "바틱 체험 공방"], ["가격 흥정 가능 · 카드 안 되는 가게도 있음"],
                    [WK("Central Market, Kuala Lumpur")], PH["central"]),
    "my-guandi": G("관디 템플 (关帝庙)", "Kuil Guan Di 关帝庙", "Jalan Tun H S Lee, 50000 Kuala Lumpur",
                   "1888년에 세운 관우(관제) 사당. 주황빛 외관이 눈에 띄며, 관우의 청룡언월도를 들어 보면 복이 온다는 이야기가 있습니다.",
                   [("이름 뜻", "关帝 = 관우를 높여 부르는 이름 · 庙 = 사당")],
                   ["차이나타운 산책 동선 한가운데", "맞은편에 힌두 사원 스리 마하마리아만"],
                   ["향 연기가 많음 · 사진 촬영은 예의 있게"], [WK("Kuala Lumpur Guan Di Temple")], PH["guandi"]),
    "my-chinatown": G("차이나타운 · 페탈링 거리", "Chinatown Kuala Lumpur (Petaling Street)", "Jalan Petaling, 50000 Kuala Lumpur",
                      "지붕 덮인 시장 거리와 오래된 커피숍(꼬삐띠암)이 이어지는 KL 차이나타운. 면 요리·닭죽 같은 가벼운 한 끼가 많습니다.",
                      [("이날의 식당", "Kaw Kaw Malaya(4.3) · Tamu Kopitiam(4.5)"), ("교통", "파사르 세니역에서 도보")],
                      ["관디 템플·콰이차이홍·센트럴 마켓과 도보권"], ["노점은 현금 위주"], [WK("Petaling Street")], PH["petaling"]),
    "my-durian": G("Durich (榴瑞) 두리안 빙수", "Durich 榴瑞", "Chinatown, 50000 Kuala Lumpur",
                   "말레이시아 대표 품종 무상킹(D197) 두리안을 얹은 빙수 카페. 이번 여행에서 남편이 꼽은 최고의 음식이라 마지막 날 다시 찾았습니다.",
                   [("무상킹", "말레이시아 파항주 등에서 나는 두리안 품종 · 진하고 쌉쌀한 단맛"), ("평점", "구글 4.3")],
                   ["두리안이 처음이어도 빙수로 먹으면 부담이 적음"], ["호텔에 두리안 반입 금지인 곳이 많음"],
                   [WK("Musang King")], PH["durian"]),
    "my-m118": G("메르데카 118", "Merdeka 118", "Jalan Hang Jebat, 50150 Kuala Lumpur",
                 "2023년 완공된 높이 678.9m의 초고층 빌딩으로 세계 두 번째 높이입니다. 차이나타운에서 가까워 로비를 둘러보기 좋습니다.",
                 [("높이", "678.9m · 118층")], ["차이나타운·페탈링 거리에서 올려다보는 풍경"], ["전망대 개방 여부는 방문 전 확인"],
                 [WK("Merdeka 118")], PH["m118"]),
    "my-bintang": G("부킷빈탕 · 파빌리온", "Bukit Bintang · Pavilion Kuala Lumpur", "Jalan Bukit Bintang, 55100 Kuala Lumpur",
                    "KL 최대 쇼핑·유흥 거리. 파빌리온 몰에서 KLCC 공원까지 이어지는 지붕 있는 보행로를 따라 트윈타워 야경까지 걸을 수 있습니다.",
                    [("교통", "모노레일 부킷빈탕역"), ("이동", "파빌리온 → KLCC 보행로 약 15분")],
                    ["저녁이 가장 활기참", "잘란 알로 야시장과 바로 옆"], ["소매치기 주의"], [WK("Bukit Bintang")], PH["bintang"]),
    "my-alor": G("잘란 알로 야시장", "Jalan Alor", "Jalan Alor, Bukit Bintang, 50200 Kuala Lumpur",
                 "부킷빈탕 옆 먹자골목. 저녁이면 길 양쪽에 테이블이 깔리고 사테, 볶음면, 해산물 노점이 이어집니다.",
                 [("이날의 식당", "잘란 알로 푸드 스트리트(4.4) · Meng Kee Grill Fish(3.9)")],
                 ["여러 가게를 조금씩 맛보기 좋음"], ["가격표 확인 후 주문 · 현금 준비", "호객이 적극적"],
                 [WK("Jalan Alor")], PH["alor"]),
    "my-batu": G("바투 동굴 (Batu Caves)", "Batu Caves", "Gombak, 68100 Batu Caves, Selangor",
                 "KL 북쪽 석회암 언덕의 동굴 사원. 1891년 힌두교 성지가 되었고, 입구의 황금빛 무루간 신상과 272개의 무지개 계단이 상징입니다.",
                 [("이번 여행", "일반 택시 요금이 안 맞아 중간에 내려 그랩으로 이동 · 돌아올 땐 열차"),
                  ("복장", "무릎 가리는 옷 (입구에서 천 대여)")],
                 ["아침 일찍 가면 덜 덥고 한적함"], ["원숭이가 음식·비닐봉지를 낚아챔", "계단이 가팔라 물 필수"],
                 [WK("Batu Caves")], PH["batu"]),
    "my-geetha": G("Geetha's Souvenirs & Cafe", "Geetha's Souvenirs & Cafe", "Batu Caves, 68100 Selangor",
                   "바투 동굴 앞 기념품 가게 2층 카페. 계단을 오르내린 뒤 커피와 간식으로 쉬어 가기 좋습니다.",
                   [("이번 여행", "커피와 간식 · 화장실 1링깃")], ["동굴 입구 바로 앞"], ["화장실 이용료 잔돈 준비"], [], PH["batu"], "바투 동굴 풍경"),
    "my-komuter": G("KTM 코뮤터 바투 동굴역", "KTM Komuter Batu Caves", "Batu Caves, 68100 Selangor",
                    "바투 동굴 바로 앞 종착역에서 KL 센트럴 방향으로 가는 근교 열차. 차량이 깨끗하고 요금이 저렴합니다.",
                    [("이번 여행", "13:00 열차로 시내 복귀 · 그랩보다 낫다는 평"), ("소요", "KL 센트럴까지 약 30~40분")],
                    ["막히는 도로를 피할 수 있음"], ["배차 간격이 길 수 있어 시간표 확인"], [WK("Batu Caves Komuter station")], PH["batu"][:1]),
    "my-iamm": G("이슬람 예술 박물관 · 국립 모스크", "Muzium Kesenian Islam · Masjid Negara", "Jalan Lembah Perdana, 50480 Kuala Lumpur",
                 "동남아 최대 규모의 이슬람 예술 박물관과, 1965년 문을 연 말레이시아 국립 모스크가 걸어서 몇 분 거리에 있습니다.",
                 [("입장료", "박물관 20링깃"), ("모스크", "예배 시간 외 관광객 입장 · 입구에서 가운 대여")],
                 ["박물관의 돔 천장과 타일 장식", "국립 식물원과 이어지는 동선"], ["금요일 낮 예배 시간에는 모스크 관람 제한"],
                 [WK("Islamic Arts Museum Malaysia"), WK("National Mosque of Malaysia")], PH["iamm"]),
    "my-moza": G("MOZA 레스토랑", "MOZA Restaurant (IAMM)", "Jalan Lembah Perdana, 50480 Kuala Lumpur",
                 "이슬람 예술 박물관 안에 있는 중동 요리 식당. 관람 중간에 점심을 해결하기 좋습니다.",
                 [("메뉴", "중동식 그릴·쌀 요리")], ["박물관 안이라 시원함"], ["박물관 운영 시간에 맞춰 영업"], [], PH["iamm"][:2], "이슬람 예술 박물관"),
    "my-botani": G("국립 식물원 (페르다나 보타니컬 가든)", "Taman Botani Perdana", "Jalan Kebun Bunga, 50480 Kuala Lumpur",
                   "KL 도심 속 넓은 공원. 호수와 산책로, 새 공원·나비 공원이 이어져 있습니다.",
                   [("이번 여행", "천둥이 쳐서 일찍 그랩으로 숙소 복귀")], ["모스크·박물관과 도보권"],
                   ["오후엔 소나기가 잦음 · 우산 필수"], [WK("Perdana Botanical Garden")], PH["botani"]),
    "my-petronas": G("페트로나스 트윈타워 야경", "Menara Berkembar Petronas (KLCC)", "Kuala Lumpur City Centre, 50088 Kuala Lumpur",
                     "높이 452m의 쌍둥이 빌딩. 1998~2004년 세계에서 가장 높은 건물이었고, 지금도 세계에서 가장 높은 쌍둥이 빌딩입니다.",
                     [("추천", "KLCC 공원 분수 쪽에서 올려다보는 야경"), ("이동", "도보 경로가 불편해 그랩 추천")],
                     ["여행에서 가장 기억에 남는 곳으로 꼽힘"], ["전망대(스카이브리지)는 미리 예약"],
                     [WK("Petronas Towers")], PH["petronas"]),
    "my-szb": G("수방 공항 (술탄 압둘 아지즈 샤 공항)", "Lapangan Terbang Sultan Abdul Aziz Shah (Subang)", "47200 Subang, Selangor",
                "KL 시내에서 가까운 옛 국제공항. 지금은 Firefly 등 프로펠러기 국내선·근거리 노선이 뜨고 내립니다.",
                [("이번 여행", "10/9 09:55 Firefly FY1436 → 페낭 · 10/11 OD1165로 도착"),
                 ("시내에서", "그랩 약 30분 · 10링깃 안팎")],
                ["KLIA보다 훨씬 가깝고 작아 수속이 빠름", "활주로까지 걸어가 소형기에 탑승"],
                ["예약 그랩은 기사 배정이 출발 40~50분 전에야 됨"], [WK("Sultan Abdul Aziz Shah Airport")], PH["szb"]),
    "my-pen": G("페낭 국제공항", "Lapangan Terbang Antarabangsa Pulau Pinang", "11900 Bayan Lepas, Pulau Pinang",
                "페낭섬 남쪽 바얀 레파스에 있는 공항. 조지타운까지 그랩으로 25~40분 걸립니다.",
                [("이번 여행", "10/9 10:50 도착 · 10/11 10:26 OD1165 출발"), ("그랩", "조지타운 ↔ 공항 약 23~50링깃")],
                ["이륙 후 창밖으로 페낭대교가 보임"], ["키오스크가 안 될 때가 있어 카운터 수속 시간 여유"],
                [WK("Penang International Airport")], PH["pen"]),
    "my-tehhiang": G("Teh-Hiang Wen Hua 바쿠테", "Teh-Hiang Wen Hua Bak Kut Teh", GT,
                     "돼지갈비를 약재 국물에 끓인 바쿠테(肉骨茶) 식당. 맑은 기본 바쿠테와 진한 양념(드라이) 바쿠테를 함께 먹었습니다. 아내가 꼽은 여행 최고의 음식.",
                     [("이름 뜻", "肉骨茶 = 고기·뼈·차 (차와 함께 먹는 갈비탕)")], ["밥·유탸오(튀긴 빵)를 국물에 적셔 먹기"],
                     ["점심 이후 재료 소진되는 집이 많음"], [WK("Bak kut teh")], PH["bkt"]),
    "my-bkt2": G("바쿠테 점심", "Bak Kut Teh", GT,
                 "극락사 다녀온 뒤 바쿠테를 한 번 더. 기본 바쿠테와 간장 조림을 두 그릇씩 나눠 먹었습니다.",
                 [("이름 뜻", "肉骨茶 = 고기·뼈·차")], ["비 오는 날 따뜻한 국물"], [], [WK("Bak kut teh")], PH["bkt"]),
    "my-eando": G("이스턴 앤드 오리엔탈 호텔 (E&O)", "Eastern & Oriental Hotel", "10 Lebuh Farquhar, George Town, 10200 Pulau Pinang",
                  "1885년 문을 연 조지타운의 대표 콜로니얼 호텔. 바닷가 잔디 정원과 흰 건물이 아름답습니다.",
                  [("이번 여행", "애프터눈 티는 단 메뉴뿐이라 예약 취소")], ["로비·정원은 둘러보기 좋음"],
                  ["애프터눈 티는 예약 필수"], [WK("Eastern & Oriental Hotel")], PH["eando"]),
    "my-macalisterz": G("Macalisterz George Town · 36층 스카이풀", "Macalisterz George Town", "Jalan Macalister, George Town, 10400 Pulau Pinang",
                        "조지타운 마칼리스터 거리의 고층 숙소. 36층 스카이풀에서 시내와 바다를 내려다보며 아침저녁으로 수영했습니다.",
                        [("숙박", "10/9 – 10/11 (2박)")], ["여행에서 가장 기억에 남는 곳으로 꼽힘", "구시가 식당가까지 그랩 10분"],
                        ["스카이풀 운영 시간 확인"], [], PH["georgetown"], "조지타운 시내"),
    "my-zus": G("ZUS Coffee (Macalister)", "ZUS Coffee, Macalister", "Jalan Macalister, George Town, 10400 Pulau Pinang",
                "말레이시아 커피 체인. 숙소 근처에서 아침 라테를 마셨습니다.", [], ["앱 주문·카드 결제 가능"], [], [], PH["georgetown"], "조지타운 시내"),
    "my-esplanade": G("시청 광장 · 콘월리스 요새 · 빅토리아 시계탑", "Padang Kota Lama · Kota Cornwallis", "Lebuh Light, George Town, 10200 Pulau Pinang",
                      "조지타운 해안 산책 코스. 영국 동인도회사가 18세기 말 세운 콘월리스 요새, 시청 앞 잔디 광장(파당), 빅토리아 여왕 즉위 60주년 기념 시계탑이 모여 있습니다.",
                      [("이번 여행", "18:00 해안 산책 · 다음 날 이 광장에서 드론 쇼")],
                      ["해 질 녘 바닷바람이 시원함"], ["저녁엔 모기 대비"], [WK("Fort Cornwallis"), WK("Queen Victoria Memorial Clock Tower")], PH["esplanade"]),
    "my-drone": G("퍼블릭 뱅크 60주년 드론 쇼 · 불꽃놀이", "Padang Kota Lama", "Lebuh Light, George Town, 10200 Pulau Pinang",
                  "시청 앞 광장(파당 코타 라마)에서 열린 드론 쇼와 불꽃놀이. 붐비지 않아 여유 있게 봤습니다.",
                  [("장소", "파당 코타 라마 · 콘월리스 요새 옆")], ["여행에서 기억에 남는 곳으로 꼽힘"],
                  ["행사 날은 주변 도로가 막힘 · 일찍 도착"], [], PH["esplanade"], "행사가 열린 광장 일대"),
    "my-omelette": G("Amy Seafood Omelette", "Amy Seafood Omelette", GT,
                     "굴·새우를 넣어 바삭하게 부친 오믈렛(오첸·오루악) 노점. 페낭 호커 음식의 단골 메뉴입니다.",
                     [("가격", "큰 것 26링깃"), ("이름", "蚝煎 오첸 = 굴전")], ["칠리소스를 곁들이면 감칠맛"], ["현금 준비"],
                     [WK("Oyster omelette")], PH["omelette"]),
    "my-chew": G("츄 제티 (姓周桥)", "Chew Jetty 姓周桥", "Pengkalan Weld, George Town, 10300 Pulau Pinang",
                 "19세기 중국 복건성에서 온 주(周)씨 집안이 바다 위에 지은 수상 가옥 마을. 나무 다리를 따라 집과 기념품 가게가 이어지며 유네스코 세계유산 구역에 속합니다.",
                 [("이번 여행", "기념품 쇼핑 · ‘자전거 탄 남매’ 벽화 발견")], ["해 질 녘 바다 풍경"],
                 ["주민이 사는 집이니 조용히 · 저녁엔 일찍 닫음"], [WK("Clan Jetties")], PH["chew"]),
    "my-mingbaba": G("Ming Baba Nyonya 뇨냐 요리", "Ming Baba Nyonya Cuisine", GT,
                     "중국계 이주민과 말레이 문화가 섞여 생긴 페라나칸(뇨냐) 요리. 향신료와 코코넛, 새콤한 타마린드를 쓴 요리를 넷이 네 가지 나눠 먹었고, 여행 최고의 식사로 꼽혔습니다.",
                     [("이름 뜻", "Baba = 페라나칸 남성 · Nyonya = 여성")], ["여럿이 여러 접시를 나눠 먹기 좋음"],
                     ["인기 집은 예약 권장"], [WK("Peranakan cuisine")], PH["nyonya"]),
    "my-cheevit": G("Cheevit Cheeva 딸기 빙수", "Cheevit Cheeva", GT,
                    "태국식 빙수 디저트 카페. 저녁 식사 뒤 넷이 딸기 빙수 하나를 나눠 먹었습니다.",
                    [], ["양이 많아 나눠 먹기 좋음"], [], [], PH["ice"], "말레이시아식 빙수 (참고 사진)"),
    "my-fourbeans": G("Four Beans 디저트", "Four Beans", GT,
                      "콩·떡을 올린 빙수와 단팥 디저트 카페. 구글 4.8.", [("평점", "구글 4.8")], ["둘이 하나 나눠 먹기"], [], [], PH["ice"], "빙수 디저트 (참고 사진)"),
    "my-fuerdai": G("Fu Er Dai 딤섬", "Fu Er Dai Dim Sum", GT,
                    "아침 딤섬 집. 넷이 열 접시 넘게 시켜 먹었습니다. 구글 4.5.",
                    [("평점", "구글 4.5")], ["아침 일찍 가야 종류가 많음"], ["주말 오전 대기"], [WK("Dim sum")], PH["dimsum"], "딤섬 (참고 사진)"),
    "my-floating": G("탄중 붕아 플로팅 모스크", "Masjid Terapung Tanjung Bungah", "Tanjung Bungah, 11200 Pulau Pinang",
                     "바다 위 기둥에 세워 밀물 때 물에 떠 있는 것처럼 보이는 모스크. 페낭 북쪽 해안 길에 있습니다.",
                     [("추천", "만조 때 방문")], ["바투 페링기 가는 길에 잠시 들르기 좋음"], ["예배 시간 피하기 · 단정한 복장"],
                     [WK("Tanjung Bungah Floating Mosque")], PH["floating"]),
    "my-rasasayang": G("샹그릴라 라사 사양 리조트", "Shangri-La Rasa Sayang, Penang", "Batu Ferringhi, 11100 Pulau Pinang",
                       "바투 페링기 해변의 리조트. 넓은 정원과 해변을 둘러봤습니다.",
                       [("지역", "바투 페링기 해변")], ["해변 산책 · 일몰"], ["투숙객 전용 구역 주의"], [WK("Batu Ferringhi")], PH["ferringhi"], "바투 페링기 해변"),
    "my-hill": G("페낭 힐 (Bukit Bendera)", "Bukit Bendera (Penang Hill)", "Air Itam, 11500 Pulau Pinang",
                 "해발 약 830m의 언덕. 1923년 개통한 등산 열차(푸니쿨라)로 정상에 오르면 조지타운과 페낭대교가 내려다보입니다.",
                 [("이번 여행", "12:40 입구 도착 · 폭우로 등반 포기")], ["맑은 날 해 질 녘 전망"],
                 ["비·구름 낀 날은 전망이 없음 · 날씨 확인 후 출발"], [WK("Penang Hill")], PH["hill"]),
    "my-keklok": G("극락사 (Kek Lok Si · 极乐寺)", "Kek Lok Si 极乐寺", "Air Itam, 11500 Pulau Pinang",
                   "1890년대에 짓기 시작한 동남아 최대급 불교 사찰. 중국·태국·미얀마 양식을 합친 7층 만불탑과 거대한 관음상이 있습니다.",
                   [("이번 여행", "차로 위쪽까지 이동(주차 3링깃) · 지인 자녀 대학 합격 기원 쪽지 작성"),
                    ("경사 엘리베이터", "관음상 쪽으로 오르는 유료 엘리베이터")],
                   ["기와·쪽지에 소원을 적어 올리기", "언덕 위에서 보는 조지타운"], ["계단이 많아 편한 신발"],
                   [WK("Kek Lok Si")], PH["keklok"]),
    "my-india": G("Sri Ananda Bahwan · 리틀 인디아", "Sri Ananda Bahwan, Little India", "Lebuh Penang, George Town, 10200 Pulau Pinang",
                  "조지타운 리틀 인디아의 남인도 식당. 옆자리 인도 손님이 추천한 채식 요리와 난을 먹었습니다. 거리에는 인도 음악과 향신료 가게가 가득합니다.",
                  [("이번 여행", "피자집 대기 1시간이라 포기하고 들어감")], ["채식 메뉴가 다양하고 저렴"], ["손으로 먹는 문화 · 오른손 사용"],
                  [WK("Little India, Penang")], PH["india"]),
    "my-ahsoon": G("아순거 복건면 (Ah Soon Kor Hokkien Mee)", "Ah Soon Kor Hokkien Mee 亚顺哥福建面", GT,
                   "새우 머리와 돼지뼈로 낸 붉은 국물의 페낭식 복건면(새우국수) 노점. 볶음면과 함께 페낭 마지막 끼니로 먹었습니다.",
                   [("페낭 복건면", "국물 있는 새우국수 · KL의 볶은 복건면과 다름")], ["매운 삼발은 조금씩 풀기"], ["현금만 받는 곳이 많음"],
                   [WK("Hokkien mee")], PH["hokkien"]),
    "my-madamkwans": G("Madam Kwan's (Sunway 163 Mall)", "Madam Kwan's, Sunway 163 Mall", "163 Jalan Kiara, Mont Kiara, 50480 Kuala Lumpur",
                       "나시 르막(코코넛 밥) 등 말레이 가정식을 깔끔하게 내는 말레이시아 체인 식당.",
                       [("대표 메뉴", "나시 르막 · 나시 볼라잉 · 첸돌")], ["맵기가 적당해 처음 먹기 좋음"], [],
                       [WK("Nasi lemak")], PH["nasilemak"], "나시 르막 (참고 사진)"),
    "my-kwaichai": G("콰이차이홍 (鬼仔巷) 벽화 골목", "Kwai Chai Hong 鬼仔巷", "Lorong Panggung, Chinatown, 50000 Kuala Lumpur",
                     "옛 차이나타운 생활을 그린 벽화로 되살린 뒷골목. 근처에서 러시아 화가 줄리아 볼치코바의 「The Goldsmith(금세공인)」 벽화도 볼 수 있습니다.",
                     [("이름 뜻", "鬼仔巷 = ‘꼬마 도깨비 골목’ (옛날 골목을 뛰놀던 아이들)")], ["낮에도 밤 조명도 사진 명소"],
                     ["좁은 골목이라 붐비는 시간 피하기"], [], PH["kwaichai"]),
    "my-pikwah": G("Pik Wah Bar & Cafe 碧华楼", "Pik Wah Bar & Cafe 碧华楼", "Chinatown, 50000 Kuala Lumpur",
                   "콰이차이홍 근처 로컬 중식당. 구글 3.9였지만 저렴하고 만족스러웠던 곳 — ‘별점은 참고만’이라는 이번 여행의 교훈.",
                   [("평점", "구글 3.9")], ["가성비 좋은 한 끼"], [], [], PH["petaling"], "차이나타운"),
    "my-huat": G("Huat n Co.", "Huat n Co.", "Chinatown, 50000 Kuala Lumpur",
                 "차이나타운의 감성 카페. 난양식 아이스 커피와 코피오(블랙커피)를 마셨습니다.",
                 [("가격", "난양 아이스 커피 5.9링깃 · 코피오 4.5링깃"), ("용어", "Kopi = 연유 커피 · Kopi-O = 블랙")],
                 ["더운 오후 쉬어 가기"], [], [], PH["kwaichai"][:1] + PH["petaling"][:1], "차이나타운"),
    "my-163": G("Sunway 163 Mall · 청학골", "Sunway 163 Mall", "163 Jalan Kiara, Mont Kiara, 50480 Kuala Lumpur",
                "몽키아라의 쇼핑몰. 한식 숯불구이 집 청학골에서 친구 부부와 마지막 저녁을 먹었습니다.",
                [("이번 여행", "10/11 점심(Madam Kwan's) · 10/12 저녁(청학골)")], ["한식당·카페가 많음"], ["공항(KLIA)까지 그랩 약 1시간"],
                [], PH["montkiara"][1:] + PH["montkiara"][:1], "몽키아라"),
    "my-seoul": G("한강 · 성내천 산책", "", "",
                  "귀국한 날 저녁, 반려견 토리와 한강과 성내천을 걸었습니다.", [], ["여행 후 일상으로 돌아오는 산책"], [], [], PH["seoul"], "잠실 한강"),
}

# 일정(일차, 순서) → 장소 안내
MAP = {
    1: ["my-icn", "my-klia", "my-quill", "my-montkiara"],
    2: ["my-quill", "my-merdeka", "my-central", "my-guandi", "my-chinatown", "my-durian", "my-m118", "my-quill", "my-bintang", "my-alor"],
    3: ["my-quill", "my-batu", "my-geetha", "my-komuter", "my-iamm", "my-moza", "my-botani", "my-petronas"],
    4: ["my-quill", "my-szb", "my-szb", "my-pen", "my-tehhiang", "my-eando", "my-macalisterz", "my-esplanade", "my-omelette",
        "my-chew", "my-mingbaba", "my-cheevit", "my-macalisterz"],
    5: ["my-macalisterz", "my-fuerdai", "my-floating", "my-rasasayang", "my-hill", "my-keklok", "my-bkt2", "my-fourbeans",
        "my-macalisterz", "my-india", "my-drone"],
    6: ["my-macalisterz", "my-zus", "my-ahsoon", "my-pen", "my-pen", "my-hyatt", "my-madamkwans"],
    7: ["my-montkiara", "my-chinatown", "my-kwaichai", "my-pikwah", "my-huat", "my-durian", "my-163", "my-klia", "my-klia"],
    8: ["my-icn", "my-seoul"],
}


def rows():
    return [dict(id=k, **v) for k, v in GUIDES.items()]


def links():
    return [{"day_number": d, "position": p, "guide_id": g} for d, gs in MAP.items() for p, g in enumerate(gs)]


def sql():
    J = lambda o: "$kt$" + json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "$kt$::jsonb"
    assert all(g in GUIDES for gs in MAP.values() for g in gs)
    return "\n".join([
        "begin;",
        "insert into spot_guides (id,name,local_name,address,summary,info,good,caution,sources,photos,photo_note) "
        f"select x.id,x.name,nullif(x.local_name,''),nullif(x.address,''),x.summary,x.info,x.good,x.caution,x.sources,x.photos,x.photo_note "
        f"from jsonb_to_recordset({J(rows())}) as x(id text,name text,local_name text,address text,summary text,info jsonb,good jsonb,"
        "caution jsonb,sources jsonb,photos jsonb,photo_note text) "
        "on conflict (id) do update set name=excluded.name,local_name=excluded.local_name,address=excluded.address,summary=excluded.summary,"
        "info=excluded.info,good=excluded.good,caution=excluded.caution,sources=excluded.sources,photos=excluded.photos,photo_note=excluded.photo_note;",
        f"update trip_stops s set guide_id=x.guide_id from jsonb_to_recordset({J(links())}) as x(day_number int,position int,guide_id text) "
        f"where s.trip_id='{TRIP}' and s.day_number=x.day_number and s.position=x.position;",
        "commit;",
    ])


if __name__ == "__main__":
    if sys.argv[1:] == ["snapshot"]:
        p = R / "src/data/dbSnapshot.json"
        snap = json.loads(p.read_text(encoding="utf-8"))
        ids = set(GUIDES)
        snap["guides"] = [g for g in snap["guides"] if g["id"] not in ids] + [
            {k: (v if v != "" else None) for k, v in r.items()} for r in rows()]
        lk = {(l["day_number"], l["position"]): l["guide_id"] for l in links()}
        for s in snap["stops"]:
            if s["trip_id"] == TRIP:
                s["guide_id"] = lk.get((s["day_number"], s["position"]))
        p.write_text(json.dumps(snap, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("snapshot ok", len(snap["guides"]))
    else:
        print(sql())


def compact_sql():
    """같은 내용을 짧게: 사진은 (해시 경로, 파일 이름, 출처) 사전으로, 위키 링크는 제목만 보내고 DB에서 조립."""
    pdict, pkey = {}, {}
    for g in GUIDES.values():
        for ph in g["photos"]:
            if ph["src"].startswith("https://upload.wikimedia.org/") and ph["src"] not in pkey:
                n = ph["page"].split("File:", 1)[1]
                t = "/thumb/" in ph["src"]
                h = ph["src"].split("/commons/")[1].removeprefix("thumb/")[:4]
                k = f"p{len(pdict)}"
                pkey[ph["src"]] = k
                pdict[k] = {"h": h, "n": n, "c": ph["credit"], "t": int(t)}
    gs = []
    for gid, g in GUIDES.items():
        assert all(s["label"] == "Wikipedia · " + s["url"].rsplit("/", 1)[1].replace("_", " ") for s in g["sources"])
        gs.append({"id": gid, "name": g["name"], "l": g["local_name"], "a": g["address"], "s": g["summary"],
                   "i": [[x["label"], x["value"]] for x in g["info"]], "g": g["good"], "c": g["caution"],
                   "w": [s["url"].rsplit("/", 1)[1].replace("_", " ") for s in g["sources"]],
                   "p": [pkey.get(ph["src"], ph) for ph in g["photos"]], "n": g["photo_note"]})
    J = lambda o: "$kt$" + json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "$kt$::jsonb"
    U = "'https://upload.wikimedia.org/wikipedia/commons/'"
    return f"""with p as (select key k, value v from jsonb_each({J(pdict)})),
g as (select * from jsonb_to_recordset({J(gs)}) as x(id text,name text,l text,a text,s text,i jsonb,g jsonb,c jsonb,w jsonb,p jsonb,n text))
insert into spot_guides (id,name,local_name,address,summary,info,good,caution,sources,photos,photo_note)
select g.id,g.name,nullif(g.l,''),nullif(g.a,''),g.s,
 coalesce((select jsonb_agg(jsonb_build_object('label',e->>0,'value',e->>1) order by o) from jsonb_array_elements(g.i) with ordinality t(e,o)),'[]'),
 g.g,g.c,
 coalesce((select jsonb_agg(jsonb_build_object('label','Wikipedia · '||(e#>>'{{}}'),'url','https://en.wikipedia.org/wiki/'||replace(e#>>'{{}}',' ','_')) order by o) from jsonb_array_elements(g.w) with ordinality t(e,o)),'[]'),
 coalesce((select jsonb_agg(case when jsonb_typeof(e)='object' then e else (select jsonb_build_object(
   'src',{U}||case when (p.v->>'t')='1' then 'thumb/'||(p.v->>'h')||'/'||(p.v->>'n')||'/960px-'||(p.v->>'n') else (p.v->>'h')||'/'||(p.v->>'n') end,
   'page','https://commons.wikimedia.org/wiki/File:'||(p.v->>'n'),'credit',p.v->>'c') from p where p.k=e#>>'{{}}') end order by o)
   from jsonb_array_elements(g.p) with ordinality t(e,o)),'[]'),
 g.n
from g
on conflict (id) do update set name=excluded.name,local_name=excluded.local_name,address=excluded.address,summary=excluded.summary,
 info=excluded.info,good=excluded.good,caution=excluded.caution,sources=excluded.sources,photos=excluded.photos,photo_note=excluded.photo_note;
update trip_stops s set guide_id=x.guide_id from jsonb_to_recordset({J(links())}) as x(day_number int,position int,guide_id text)
 where s.trip_id='{TRIP}' and s.day_number=x.day_number and s.position=x.position;
select md5(string_agg(id||photos::text||info::text||sources::text, '|' order by id)) h, count(*) n from spot_guides where id like 'my-%';"""
