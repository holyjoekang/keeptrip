"""계림·양삭 일정(trip-guilin-2027) 일정별 사진·안내 → spot_guides, trip_stops.guide_id.
사용: python3 scripts/add_guilin_guides.py > guilin.sql   (DB에서 실행 후 `python3 scripts/add_bestseller_packages.py pull`)
사진: 위키미디어 공용(자유 라이선스). 저작자·라이선스는 scripts/data/guilin_photos.json, 화면에는 사진 아래 표시.
"""
import hashlib, json
from pathlib import Path

R = Path(__file__).resolve().parent.parent
TRIP = "trip-guilin-2027"
PH = json.loads((R / "scripts/data/guilin_photos.json").read_text(encoding="utf-8"))
REF = "참고 이미지 (실제 제공 메뉴·시설과 다를 수 있음)"
HOTEL = "숙소 미확정 · 호텔이 아닌 도시 전경 참고 사진"
I = lambda **k: [{"label": a.replace("_", " "), "value": b} for a, b in k.items()]


def G(name, summary, local="", address="", info=(), caution=(), note=None):
    return dict(name=name, local_name=local, address=address, summary=summary, info=list(info), good=[],
                caution=list(caution), sources=[], photo_note=note)


KWL = ("桂林两江国际机场", "广西桂林市临桂区两江镇")
GUIDES = {
 "icn": G("인천국제공항 제1터미널", "3층 출국장 14번 출입문(N카운터 옆) 하나투어 테이블에서 미팅합니다. 인솔자 없이 출발하는 일정입니다.", info=I(미팅_장소="3층 14번 출입문 · 하나투어 1~4번 테이블")),
 "out": G("제주항공 7C8611 인천 → 계림", "인천에서 계림 양강 국제공항까지 약 4시간 15분 비행합니다.", info=I(비행_시간="약 4시간 15분", 기내식="불포함(유료)"), note="같은 항공사 참고 사진"),
 "kwl": G("계림 양강 국제공항 两江国际机场", "4월 25일 새벽에 도착해 하나투어 피켓을 든 현지 투어매니저를 만납니다.", *KWL, info=I(시차="한국보다 1시간 늦음")),
 "hotelg": G("계림 호텔", "머큐어 계림호텔 / 계림 그랜드 링크 호텔 / 계림 캐리 국제 호텔 중 1곳 예정입니다.", caution=["호텔은 아직 확정 전입니다. 확정 후 현지 주소를 확인하세요."], note=HOTEL),
 "breakfast": G("호텔 조식", "호텔에서 아침 식사를 하고 하루 일정을 시작합니다.", note=REF),
 "elephant": G("상비산 象鼻山", "코끼리가 강물에 코를 담그고 물을 마시는 듯한 모양의 바위산입니다. 코와 다리 사이의 둥근 구멍 수월동(水月洞)이 볼거리입니다.", "象鼻山（象山景区）", "广西桂林市象山区"),
 "diecai": G("첩채산 叠彩山", "비단을 겹겹이 쌓은 듯한 암층에서 이름이 붙은 산입니다. 정상에서 이강과 계림 시내가 내려다보이고, 바위에는 옛 석각이 남아 있습니다.", "叠彩山", "广西桂林市叠彩区", caution=["계단이 이어지니 미끄럽지 않은 신발이 좋습니다."]),
 "noodle": G("계림 쌀국수 桂林米粉", "둥근 쌀국수에 간장 양념(루수이)과 고기, 볶은 땅콩, 절인 채소를 얹어 비벼 먹고, 나중에 육수를 부어 먹기도 하는 계림 대표 음식입니다.", caution=["땅콩 알레르기가 있으면 미리 빼 달라고 하세요."], note=REF),
 "yushan": G("우산공원 虞山公园", "순임금(우순)과 관련된 전설이 전해지는 이강 변의 산과 공원입니다.", "虞山公园", "广西桂林市叠彩区", note="우산공원 사진이 아닌, 인근 첩채산에서 본 이강 전경"),
 "yaoshan": G("요산 케이블카 尧山", "계림 시내 동쪽의 산으로, 리프트를 타고 올라 봉우리가 겹쳐지는 풍경을 봅니다. 왕복 탑승이 포함되어 있습니다.", "尧山景区", "广西桂林市七星区", caution=["사진은 리모델링(2024년 11월) 이전 모습일 수 있습니다.", "산 위는 바람이 있으니 겉옷을 챙기세요."]),
 "massage": G("전신마사지", "걷는 일정 뒤에 피로를 푸는 약 1시간 코스로, 상품에 포함되어 있습니다.", info=I(소요="약 1시간"), note="다른 도시의 마사지숍 참고 사진"),
 "jeyuk": G("제육쌈밥", "돼지고기 볶음을 쌈 채소에 싸 먹는 한식 특식입니다.", note=REF),
 "pagoda": G("일월쌍탑 日月双塔", "삼호(杉湖) 위에 나란히 선 금빛 일탑과 은빛 월탑입니다. 밤에 조명이 켜지면 호수에 비친 모습이 아름답습니다.", "日月双塔（杉湖）", "广西桂林市象山区", info=I(관람="외관 관람")),
 "seven": G("칠성공원 七星公园", "일곱 봉우리가 북두칠성처럼 늘어선 데서 이름이 붙은 공원입니다. 낙타를 닮은 낙타봉이 대표 볼거리입니다.", "七星公园（七星景区）", "广西桂林市七星区"),
 "wang": G("정강왕성 靖江王城", "명나라 때 계림에 봉해진 정강왕의 왕부입니다. 성벽 안에 독수봉이 솟아 있고, 현재는 광서사범대학 캠퍼스가 함께 있습니다.", "靖江王城（独秀峰·王城景区）", "广西桂林市秀峰区"),
 "dongbei": G("동북요리 东北菜 (북국촌)", "중국 동북 지방식 요리입니다. 찹쌀 옷을 입혀 튀긴 돼지고기 궈바로우(锅包肉)가 널리 알려져 있습니다.", note=REF),
 "road": G("계림 ↔ 양삭 이동", "버스로 약 1시간 20분 이동합니다. 창밖으로 카르스트 봉우리와 논이 이어집니다.", info=I(이동="버스 약 1시간 20분"), note="양삭 일대 풍경 참고 사진"),
 "idyll": G("세외도원 世外桃源", "도연명의 「도화원기」를 주제로 꾸민 관광지로, 호수와 봉우리, 소수민족 건축을 둘러봅니다.", "世外桃源景区", "广西桂林市阳朔县白沙镇"),
 "market": G("서가 재래시장 西街", "서가(西街)는 양삭의 오래된 중심 거리로, 기념품점과 음식점, 노점이 이어집니다.", "阳朔西街", "广西桂林市阳朔县阳朔镇西街", caution=["붐비는 곳이니 소지품에 주의하세요."]),
 "baeksuk": G("누룽지 닭백숙", "푹 삶은 닭에 누룽지를 곁들이는 한식 특식입니다.", note=REF),
 "yulong": G("우룡하 뗏목 遇龙河", "이강의 지류인 우룡하에서 뗏목을 타고 봉우리와 물 풍경을 즐깁니다. 야경 체험으로 진행됩니다.", "遇龙河景区", "广西桂林市阳朔县", info=I(소요="40~50분"), caution=["구명조끼를 착용하고 휴대폰은 방수팩에 넣으세요."], note="낮 풍경 참고 사진"),
 "hotely": G("양삭 호텔", "양삭 페어필드 바이 메리어트 / 라마다 와이남 길린 양수오 리조트 / 양삭 신서가 국제호텔 / 비엔나 국제호텔 중 1곳 예정입니다.", caution=["호텔은 아직 확정 전입니다. 확정 후 현지 주소를 확인하세요."], note=HOTEL),
 "li": G("이강유람 漓江", "계림에서 양삭으로 흐르는 이강을 유람선으로 돌아보는 양삭 코스입니다. 강 양쪽으로 카르스트 봉우리가 이어집니다.", "漓江", "广西桂林市阳朔县", info=I(소요="약 1시간 30분"), caution=["승선 선착장은 현지 안내를 따르세요."]),
 "beerfish": G("맥주어 啤酒鱼", "민물고기를 맥주와 토마토, 고추로 조린 양삭 대표 음식입니다.", caution=["민물고기라 잔가시를 조심하세요."], note=REF),
 "banyan": G("양삭 대용수 大榕树", "약 1,400년 된 것으로 전해지는 거대한 용수(반얀나무)로, 한 그루가 숲처럼 넓게 퍼져 있습니다.", "大榕树景区", "广西桂林市阳朔县高田镇"),
 "gallery": G("십리화랑 十里画廊", "양삭에서 월량산 방면으로 이어지는 길로, 양옆 봉우리가 그림을 늘어놓은 듯해 붙은 이름입니다.", "十里画廊", "广西桂林市阳朔县", note="십리화랑 구간의 월량산 일대"),
 "silver": G("은자암 동굴 银子岩", "종유석이 은가루처럼 반짝여 이름이 붙은 석회암 동굴입니다. 층마다 조명을 받은 종유석과 석순을 볼 수 있습니다.", "银子岩景区", "广西桂林市荔浦市马岭镇", caution=["동굴 바닥이 젖어 있을 수 있으니 미끄럼에 주의하세요."]),
 "shabu": G("소고기 샤브샤브", "끓는 육수에 소고기와 채소를 데쳐 먹는 특식입니다.", note=REF),
 "liu": G("인상유삼저 印象·刘三姐", "장예모 감독이 연출한 야외 공연입니다. 이강과 봉우리를 무대로 유삼저 전설과 소수민족의 노래를 빛과 함께 펼칩니다.", "印象·刘三姐（漓江山水剧场）", "广西桂林市阳朔县", info=I(좌석="VIP B2석"), caution=["강가 야외 공연이라 겉옷을 준비하세요."]),
 "xiang": G("상공산 전망대 相公山", "이강이 크게 휘어 도는 물굽이와 봉우리를 내려다보는 전망대입니다.", "相公山景区", "广西桂林市阳朔县", caution=["전망대까지 계단을 오릅니다."], note="이강 물굽이 일대 전망 (촬영 지점은 다를 수 있음)"),
 "haemul": G("해물탕", "조개와 새우 등 해산물을 얼큰하게 끓인 한식 특식입니다.", note=REF),
 "dongxi": G("동서항 거리 东西巷", "정강왕성 정문 앞의 옛 골목을 되살린 거리로, 벽돌 건물 사이에 상점과 먹거리가 모여 있습니다.", "东西巷", "广西桂林市秀峰区"),
 "zheng": G("정양 보행거리 正阳步行街", "계림 시내 중심의 보행자 거리로, 기념품점과 음식점이 모여 있습니다.", "正阳步行街", "广西桂林市秀峰区", note="계림 도심 밤거리 참고 사진"),
 "samgyeop": G("무제한 삼겹살", "출국 전 마지막 저녁으로 삼겹살을 먹습니다.", note=REF),
 "rivers": G("양강사호 야경 유람선 两江四湖", "이강과 도화강, 그리고 용호·삼호·계호·목룡호를 잇는 물길입니다. 유람선에서 조명을 밝힌 탑과 다리, 정자를 봅니다.", "两江四湖景区", "广西桂林市"),
 "dep": G("계림 양강 국제공항 两江国际机场", "공항으로 이동해 출국 수속을 하고 기내에서 숙박합니다.", *KWL, caution=["보조배터리는 위탁하지 말고 기내에 휴대하세요."]),
 "back": G("제주항공 7C8612 계림 → 인천", "계림에서 인천까지 약 3시간 30분 비행합니다.", info=I(비행_시간="약 3시간 30분", 조식="불포함"), note="같은 항공사 참고 사진"),
 "home": G("인천국제공항 도착", "입국 심사와 수하물 수령 후 여행을 마칩니다."),
}
MAP = {1: "icn out kwl hotelg", 2: "breakfast elephant diecai noodle yushan yaoshan massage jeyuk pagoda hotelg",
       3: "breakfast seven wang dongbei road idyll market baeksuk yulong hotely",
       4: "breakfast li beerfish banyan gallery silver shabu liu hotely",
       5: "breakfast xiang road haemul dongxi zheng samgyeop rivers dep", 6: "back home"}


def src(name):
    h = hashlib.md5(name.encode()).hexdigest()
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{name}/960px-{name if len(name.encode()) <= 160 else 'thumbnail.jpg'}"


def sql():
    """사진은 [파일 이름, 출처]만 보내고 주소는 DB에서 md5로 조립(src()와 같은 규칙)."""
    links = [(d, i, k) for d, ks in MAP.items() for i, k in enumerate(ks.split())]
    assert len(links) == 44 and {l[2] for l in links} == set(GUIDES) and all(PH[k] for k in GUIDES)
    rows = [[k, g["name"], g["local_name"], g["address"], g["summary"], [[x["label"], x["value"]] for x in g["info"]],
             g["caution"], g["photo_note"], PH[k]] for k, g in GUIDES.items()]
    J = lambda o: "$kt$" + json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "$kt$::jsonb"
    cols = "name local_name address summary info good caution sources photos photo_note".split()
    return f"""with r as (select e from jsonb_array_elements({J(rows)}) e),
up as (insert into spot_guides (id,{','.join(cols)})
select 'gl-'||(e->>0),e->>1,nullif(e->>2,''),nullif(e->>3,''),e->>4,
 coalesce((select jsonb_agg(jsonb_build_object('label',x->>0,'value',x->>1) order by o) from jsonb_array_elements(e->5) with ordinality t(x,o)),'[]'),
 '[]'::jsonb,e->6,'[]'::jsonb,
 (select jsonb_agg(jsonb_build_object('src','https://upload.wikimedia.org/wikipedia/commons/thumb/'||left(md5(x->>0),1)||'/'||left(md5(x->>0),2)||'/'||(x->>0)||'/960px-'||case when octet_length(x->>0)<=160 then x->>0 else 'thumbnail.jpg' end,
  'page','https://commons.wikimedia.org/wiki/File:'||(x->>0),'credit',(x->>1)||' · Wikimedia Commons') order by o) from jsonb_array_elements(e->8) with ordinality t(x,o)),
 e->>7 from r
on conflict (id) do update set {','.join(f'{c}=excluded.{c}' for c in cols)} returning id)
select count(*) from up;
update trip_stops s set guide_id='gl-'||x.g from (select d.key::int d,(o-1)::int p,g from jsonb_each_text({J(MAP)}) d, regexp_split_to_table(d.value,' ') with ordinality t(g,o)) x
where s.trip_id='{TRIP}' and s.day_number=x.d and s.position=x.p;
select count(*) stops,count(guide_id) linked,(select md5(string_agg(id||name||summary||coalesce(local_name,'')||(photos->0->>'src'),'|' order by id collate "C")) from spot_guides where id like 'gl-%') h from trip_stops where trip_id='{TRIP}';"""


def digest():
    return hashlib.md5("|".join(f"gl-{k}{g['name']}{g['summary']}{g['local_name']}{src(PH[k][0][0])}"
                                for k, g in sorted(GUIDES.items())).encode()).hexdigest()


if __name__ == "__main__":
    print(sql())
    print("-- 기대 해시:", digest())
