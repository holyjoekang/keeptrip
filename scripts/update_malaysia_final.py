"""말레이시아 실제 일정(2026.10.06–10.13) 반영: trips · trip_days · trip_stops.
원본: https://holyjoekang.github.io/my-travel-map/itinerary/t-2026-10-06.html
사용: python3 scripts/update_malaysia_final.py > /tmp/my.sql  (생성된 SQL을 DB에서 실행 후 supabase_sync.py pull)
기존 해설(docent)은 stop_key(stop-my-1~4)로 이어 붙입니다.
"""
import json

TRIP = "trip-malaysia-2026"
KL_HOTEL = ("Quill Residence KLCC Suites City Home", "Quill Residence KLCC Suites City Home, 1018 Jalan Sultan Ismail, 50250 Kuala Lumpur")
PG_HOTEL = ("Macalisterz George Town", "Jalan Macalister, George Town, 10400 Pulau Pinang")
MK_HOTEL = ("Hyatt House Kuala Lumpur, Mont Kiara", "1 Jalan Kiara, Mont Kiara, 50480 Kuala Lumpur")
KLIA = ("Lapangan Terbang Antarabangsa Kuala Lumpur (KLIA)", "KLIA, 64000 Sepang, Selangor")
SZB = ("Lapangan Terbang Sultan Abdul Aziz Shah (Subang)", "47200 Subang, Selangor")
PEN = ("Lapangan Terbang Antarabangsa Pulau Pinang", "11900 Bayan Lepas, Pulau Pinang")
GT = "George Town, Pulau Pinang"


def st(time, title, cat, desc=None, local=None, addr=None, fee=None, rec=None, key=None):
    return dict(time=time, title=title, category=cat, description=desc, local_name=local,
                address=addr, fee_tip=fee, is_recommended=rec, stop_key=key)


DAYS = [
    dict(date="10월 6일", dow="화", city="쿠알라룸푸르", theme="KL 도착 · KLCC 체크인과 친구 부부 첫 만남",
         hi=["인천 08:15 출발 → KUL 14:45 도착", "Quill Residence KLCC Suites City Home 체크인", "몽키아라 친구 집 저녁"],
         stops=[
             st("08:15", "인천 출발 (ICN → KUL)", "flight"),
             st("14:45", "쿠알라룸푸르 공항(KUL) 도착", "transit", "입국심사와 수하물 찾기", *KLIA),
             st("16:30", "Quill Residence KLCC Suites City Home 체크인", "hotel", "트윈타워 근처 인피니티 풀 호텔 (3박)", *KL_HOTEL),
             st("19:00", "몽키아라 친구 집에서 저녁", "food",
                "1년째 KL에 교환교수로 머무는 친구 부부와 저녁. 몽키아라는 한국인이 많이 사는 동네",
                "Mont Kiara", "Mont Kiara, 50480 Kuala Lumpur", "그랩 지갑 결제 시 3% 절약"),
         ]),
    dict(date="10월 7일", dow="수", city="쿠알라룸푸르", theme="메르데카에서 잘란 알로까지 도심 도보 여행",
         hi=["메르데카 광장 · 센트럴 마켓 · 관디 템플", "Durich 두리안 빙수 · 메르데카 118", "부킷빈탕 야경과 잘란 알로 야시장"],
         stops=[
             st("07:00", "호텔 수영장", "hotel", "25m 풀 왕복 5회로 하루 시작", *KL_HOTEL),
             st("09:00", "메르데카 광장 · 술탄 압둘 사마드 빌딩", "sightseeing", "1957년 독립을 선포한 광장",
                "Dataran Merdeka", "Jalan Raja, 50050 Kuala Lumpur"),
             st("10:00", "센트럴 마켓", "sightseeing", "아내가 말레이 무늬 가방을 25링깃에 구매",
                "Pasar Seni (Central Market)", "Jalan Hang Kasturi, 50050 Kuala Lumpur"),
             st("11:00", "차이나타운 · 관디 템플", "sightseeing", "1888년에 세운 관우 사당",
                "Kuil Guan Di 关帝庙", "Jalan Tun H S Lee, 50000 Kuala Lumpur"),
             st("12:00", "차이나타운 점심 (면과 닭죽)", "food", "Kaw Kaw Malaya(4.3) · Tamu Kopitiam(4.5)",
                "Chinatown Kuala Lumpur (Petaling Street)", "Jalan Petaling, 50000 Kuala Lumpur"),
             st("13:30", "Durich (榴瑞) 두리안 빙수", "food", "구글 4.3 · 남편이 꼽은 여행 최고의 음식",
                "Durich 榴瑞", "Chinatown, 50000 Kuala Lumpur", rec=True, key="stop-my-1"),
             st("14:30", "메르데카 118 로비 관람", "sightseeing", None,
                "Merdeka 118", "Jalan Hang Jebat, 50150 Kuala Lumpur"),
             st("15:30", "숙소에서 휴식", "hotel", "더운 한낮엔 쉬어 가기", *KL_HOTEL),
             st("18:30", "모노레일로 부킷빈탕 · 파빌리온 · 트윈타워 야경 산책", "sightseeing", None,
                "Bukit Bintang · Pavilion Kuala Lumpur", "Jalan Bukit Bintang, 55100 Kuala Lumpur"),
             st("20:00", "잘란 알로 야시장", "food", "잘란 알로 푸드 스트리트(4.4) · Meng Kee Grill Fish(3.9)",
                "Jalan Alor", "Jalan Alor, Bukit Bintang, 50200 Kuala Lumpur", "야시장은 현금 준비"),
         ]),
    dict(date="10월 8일", dow="목", city="쿠알라룸푸르", theme="바투 동굴과 이슬람 예술 · 트윈타워 야경",
         hi=["힌두 성지 바투 동굴", "국립 모스크 & 이슬람 예술 박물관", "페트로나스 트윈타워 야경"],
         stops=[
             st("07:00", "호텔 수영장", "hotel", "왕복 6회로 늘림", *KL_HOTEL),
             st("09:00", "바투 동굴 (Batu Caves)", "sightseeing",
                "1891년 시작된 힌두교 성지. 일반 택시 요금이 맞지 않아 중간에 내려 그랩으로 이동",
                "Batu Caves", "Gombak, 68100 Batu Caves, Selangor", "택시보다 그랩", True, "stop-my-2"),
             st("11:00", "Geetha's Souvenirs & Cafe", "food", "동굴 앞 카페 2층에서 커피와 간식 (화장실 1링깃)",
                "Geetha's Souvenirs & Cafe", "Batu Caves, 68100 Selangor"),
             st("13:00", "지하철 1호선으로 시내 복귀", "transit", "차량이 깨끗해 그랩보다 낫다",
                "KTM Komuter Batu Caves", "Batu Caves, 68100 Selangor"),
             st("14:00", "국립 모스크 & 이슬람 예술 박물관", "sightseeing", "박물관 입장료 20링깃",
                "Muzium Kesenian Islam · Masjid Negara", "Jalan Lembah Perdana, 50480 Kuala Lumpur"),
             st("15:30", "MOZA 레스토랑", "food", "박물관 안 중동 요리", "MOZA Restaurant (IAMM)",
                "Jalan Lembah Perdana, 50480 Kuala Lumpur"),
             st("16:30", "국립 식물원 산책", "sightseeing", "천둥이 쳐서 일찍 그랩으로 숙소 복귀",
                "Taman Botani Perdana", "Jalan Kebun Bunga, 50480 Kuala Lumpur"),
             st("19:30", "페트로나스 트윈타워 야경", "sightseeing", "도보 경로가 불편하니 그랩 추천",
                "Menara Berkembar Petronas (KLCC)", "Kuala Lumpur City Centre, 50088 Kuala Lumpur", rec=True),
         ]),
    dict(date="10월 9일", dow="금", city="KL → 페낭 (Penang)", theme="Firefly로 페낭 · 조지타운 해안과 먹방",
         hi=["FY1436 소형기로 SZB → 페낭", "36층 스카이풀 · 해안 산책 · 츄 제티", "Ming Baba 뇨냐 요리 (여행 최고의 식사)"],
         stops=[
             st("07:00", "호텔 수영장", "hotel", "왕복 10회 달성", *KL_HOTEL),
             st("07:41", "예약 그랩으로 수방(SZB) 공항 이동", "transit",
                "33분, 약 10링깃. 기사 배정은 출발 40~50분 전", *SZB, "그랩 예약은 전날 미리"),
             st("09:55", "Firefly FY1436 (SZB → PEN)", "flight", "활주로까지 걸어가 타는 소형 비행기", *SZB),
             st("10:50", "페낭 도착 · 그랩 약 40분", "transit", "기사가 구황대제 축제 소식을 알려 줌", *PEN),
             st("12:00", "Teh-Hiang Wen Hua 바쿠테", "food", "기본 바쿠테와 양념 바쿠테. 아내가 꼽은 여행 최고의 음식",
                "Teh-Hiang Wen Hua Bak Kut Teh", GT, rec=True),
             st("13:30", "이스턴 앤드 오리엔탈 호텔", "sightseeing", "애프터눈 티는 단 메뉴뿐이라 예약 취소",
                "Eastern & Oriental Hotel", "10 Lebuh Farquhar, George Town, 10200 Pulau Pinang"),
             st("15:00", "Macalisterz George Town 체크인 · 36층 스카이풀", "hotel",
                "먼저 와 있던 친구 부부와 수영 (2박)", *PG_HOTEL),
             st("18:00", "시청 광장 · 콘월리스 요새 · 빅토리아 여왕 시계탑", "sightseeing", "해안 산책",
                "Padang Kota Lama · Kota Cornwallis", "Lebuh Light, George Town, 10200 Pulau Pinang"),
             st("19:00", "Amy Seafood Omelette", "food", "굴·새우 오믈렛 (큰 것 26링깃)", "Amy Seafood Omelette", GT),
             st("19:45", "츄 제티 (Chew Jetty)", "sightseeing", "수상가옥 골목 기념품 쇼핑 · ‘자전거 탄 남매’ 벽화",
                "Chew Jetty 姓周桥", "Pengkalan Weld, George Town, 10300 Pulau Pinang"),
             st("20:30", "Ming Baba Nyonya 뇨냐 요리", "food", "넷이 뇨냐 요리 네 가지를 나눠 먹음 · 여행 최고의 식사",
                "Ming Baba Nyonya Cuisine", GT, rec=True),
             st("22:00", "Cheevit Cheeva 딸기 빙수", "food", "넷이 하나 나눠 먹기", "Cheevit Cheeva", GT),
             st("23:00", "호텔 복귀", "hotel", "시청 광장 드론 쇼 리허설은 차가 막혀 못 봄", *PG_HOTEL),
         ]),
    dict(date="10월 10일", dow="토", city="페낭 (Penang)", theme="비 오는 날의 극락사 · 리틀 인디아 · 드론 쇼",
         hi=["Fu Er Dai 딤섬", "폭우로 페낭 힐 대신 극락사", "퍼블릭 뱅크 60주년 드론 쇼와 불꽃놀이"],
         stops=[
             st("06:55", "스카이풀 수영", "hotel", "10턴 · 일출 07:05는 구름에 가림", *PG_HOTEL),
             st("09:20", "Fu Er Dai 딤섬", "food", "구글 4.5 · 넷이 열 접시 이상", "Fu Er Dai Dim Sum", GT, rec=True),
             st("10:30", "탄중 붕아 플로팅 모스크", "sightseeing", "잠시 관람",
                "Masjid Terapung Tanjung Bungah", "Tanjung Bungah, 11200 Pulau Pinang"),
             st("11:00", "샹그릴라 라사 사양 리조트", "sightseeing", "정원과 건물 구경",
                "Shangri-La Rasa Sayang, Penang", "Batu Ferringhi, 11100 Pulau Pinang"),
             st("12:40", "페낭 힐 입구 (폭우로 등반 포기)", "sightseeing", None,
                "Bukit Bendera (Penang Hill)", "Air Itam, 11500 Pulau Pinang"),
             st("13:30", "극락사 (Kek Lok Si)", "sightseeing",
                "차로 위쪽까지 이동(주차 3링깃) · 지인 자녀 대학 합격 기원 쪽지",
                "Kek Lok Si 极乐寺", "Air Itam, 11500 Pulau Pinang", rec=True, key="stop-my-3"),
             st("14:30", "바쿠테 점심", "food", "기본과 조림을 각각 두 그릇", "Bak Kut Teh", GT),
             st("15:30", "Four Beans 디저트", "food", "구글 4.8 · 둘이 나눠 먹음", "Four Beans", GT),
             st("16:10", "호텔 복귀 · 오후 수영", "hotel", None, *PG_HOTEL),
             st("19:00", "Sri Ananda Bahwan, 리틀 인디아", "food",
                "피자집 대기 1시간이라 포기 → 옆자리 인도 손님 추천 채식 요리와 난",
                "Sri Ananda Bahwan, Little India", "Lebuh Penang, George Town, 10200 Pulau Pinang"),
             st("20:30", "퍼블릭 뱅크 60주년 드론 쇼 · 불꽃놀이", "sightseeing", "붐비지 않아 여유 있게 관람",
                "Padang Kota Lama", "Lebuh Light, George Town, 10200 Pulau Pinang", rec=True),
         ]),
    dict(date="10월 11일", dow="일", city="페낭 → KL (몽키아라)", theme="페낭 마지막 아침 · 몽키아라로",
         hi=["아순거 복건면 (페낭 마지막 끼니)", "OD1165 PEN → SZB · 기내에서 페낭대교", "Madam Kwan's 말레이 요리"],
         stops=[
             st("07:00", "스카이풀 수영 · 동네 산책", "hotel", "공항 그랩은 50링깃으로 미리 예약", *PG_HOTEL),
             st("07:40", "ZUS Coffee 라테", "food", None, "ZUS Coffee, Macalister", "Jalan Macalister, George Town, 10400 Pulau Pinang"),
             st("08:00", "아순거 복건면 (Ah Soon Kor Hokkien Mee)", "food", "새우 볶음면과 복건면",
                "Ah Soon Kor Hokkien Mee 亚顺哥福建面", GT, rec=True, key="stop-my-4"),
             st("08:47", "그랩으로 페낭 공항", "transit",
                "25분 · 실제 23링깃 (예약가 50링깃보다 저렴). 기사에게 그랩 생활 이야기", *PEN, "당일 호출이 예약보다 쌌음"),
             st("10:26", "OD1165 (PEN → SZB) 이륙", "flight", "키오스크 고장으로 카운터 수속 · 기내에서 페낭대교", *PEN),
             st("11:00", "KL 도착 · Hyatt House Mont Kiara 체크인", "hotel", "1박", *MK_HOTEL),
             st("13:00", "Madam Kwan's (Sunway 163 Mall)", "food", "말레이 요리",
                "Madam Kwan's, Sunway 163 Mall", "163 Jalan Kiara, Mont Kiara, 50480 Kuala Lumpur"),
         ]),
    dict(date="10월 12일", dow="월", city="쿠알라룸푸르", theme="KL 마지막 날 · 차이나타운 다시 걷기",
         hi=["콰이차이홍 「The Goldsmith」 벽화", "벽화루 점심 · Huat n Co. 난양 커피", "청학골 친구 부부 만찬 · KUL 23:30 출발"],
         stops=[
             st("06:00", "몽키아라 아침 산책", "sightseeing", "조명이 좋은 산책로", "Mont Kiara", "Mont Kiara, 50480 Kuala Lumpur"),
             st("11:00", "체크아웃 · 그랩으로 차이나타운", "transit", "흐려서 30도 이하, 걷기 좋은 날씨",
                "Chinatown Kuala Lumpur (Petaling Street)", "Jalan Petaling, 50000 Kuala Lumpur"),
             st("12:00", "콰이차이홍 벽화 「The Goldsmith」", "sightseeing", "줄리아 볼치코바 작품",
                "Kwai Chai Hong 鬼仔巷", "Lorong Panggung, Chinatown, 50000 Kuala Lumpur"),
             st("13:40", "Pik Wah Bar & Cafe 碧华楼", "food", "구글 3.9이지만 저렴하고 만족스러움",
                "Pik Wah Bar & Cafe 碧华楼", "Chinatown, 50000 Kuala Lumpur", rec=True),
             st("14:20", "Huat n Co.", "food", "강남 카페 분위기 · 난양 아이스 커피 5.9링깃, 코피오 4.5링깃",
                "Huat n Co.", "Chinatown, 50000 Kuala Lumpur"),
             st("15:30", "Durich 두리안 빙수 재방문", "food", "택시 타자마자 소나기", "Durich 榴瑞", "Chinatown, 50000 Kuala Lumpur"),
             st("18:30", "163몰 청학골 · 친구 부부와 한식 숯불구이", "food", "저녁 후 커피까지",
                "Sunway 163 Mall", "163 Jalan Kiara, Mont Kiara, 50480 Kuala Lumpur"),
             st("22:52", "KUL Q8 게이트", "transit", None, *KLIA),
             st("23:30", "KUL → ICN 출발", "flight", None, *KLIA),
         ]),
    dict(date="10월 13일", dow="화", city="서울", theme="서울 도착 · 일상으로",
         hi=["인천 07:00 도착", "공항버스로 약 2시간 귀가", "반려견 토리와 한강·성내천 산책"],
         stops=[
             st("07:00", "인천 도착", "transit", "공항버스로 집까지 약 2시간"),
             st("18:00", "토리와 한강·성내천 산책", "sightseeing"),
         ]),
]

TRIP_FIELDS = dict(
    subtitle="KL 3박 · 페낭 2박 · 몽키아라 1박 (부부 2인 · 6박 8일)",
    duration_text="6박 8일",
    party_text="부부 2인 · KL 거주 친구 부부와 함께",
)


def q(s):
    return "null" if s is None else "$kt$" + s + "$kt$"


def main():
    days = [dict(day_number=i + 1, date=d["date"], day_of_week=d["dow"], city=d["city"], theme=d["theme"],
                 day_highlights=d["hi"]) for i, d in enumerate(DAYS)]
    stops = [{k: v for k, v in dict(day_number=i + 1, position=p, **s).items() if v is not None} for i, d in enumerate(DAYS) for p, s in enumerate(d["stops"])]
    J = lambda o: "$kt$" + json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "$kt$::jsonb"
    out = [
        "begin;",
        f"create temp table old_docent on commit drop as select stop_key, docent from trip_stops where trip_id='{TRIP}' and stop_key is not null;",
        f"update trips set subtitle={q(TRIP_FIELDS['subtitle'])}, duration_text={q(TRIP_FIELDS['duration_text'])}, "
        f"party_text={q(TRIP_FIELDS['party_text'])}, best_moments=jsonb_set(best_moments, '{{bestFood,desc}}', "
        f"to_jsonb({q('차이나타운 Durich의 진한 두리안 빙수(남편)와, 페낭 Teh-Hiang에서 먹은 기본·양념 바쿠테(아내)')}::text)), updated_at=now() where id='{TRIP}';",
        f"delete from trip_stops where trip_id='{TRIP}';",
        f"delete from trip_days where trip_id='{TRIP}' and day_number > {len(DAYS)};",
        f"insert into trip_days (trip_id, day_number, date, day_of_week, city, theme, day_highlights) "
        f"select '{TRIP}', x.day_number, x.date, x.day_of_week, x.city, x.theme, x.day_highlights from jsonb_to_recordset({J(days)}) "
        f"as x(day_number int, date text, day_of_week text, city text, theme text, day_highlights jsonb) "
        f"on conflict (trip_id, day_number) do update set date=excluded.date, day_of_week=excluded.day_of_week, "
        f"city=excluded.city, theme=excluded.theme, day_highlights=excluded.day_highlights;",
        f"insert into trip_stops (trip_id, day_number, position, stop_key, time, title, description, category, fee_tip, is_recommended, local_name, address) "
        f"select '{TRIP}', x.day_number, x.position, x.stop_key, x.time, x.title, x.description, x.category, x.fee_tip, x.is_recommended, x.local_name, x.address "
        f"from jsonb_to_recordset({J(stops)}) as x(day_number int, position int, stop_key text, time text, title text, description text, "
        f"category text, fee_tip text, is_recommended boolean, local_name text, address text);",
        f"update trip_stops s set docent=o.docent from old_docent o where s.trip_id='{TRIP}' and s.stop_key=o.stop_key;",
        "commit;",
    ]
    print("\n".join(out))


if __name__ == "__main__":
    main()
