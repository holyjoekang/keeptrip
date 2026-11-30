"""해외 일정 장소의 현지어 이름 · 택시용 현지어 주소.

형식: "DAY.순서|현지어 이름|현지어 주소"  (한국 내 장소 = 인천공항 등은 제외)
주소는 번지까지 불확실한 곳은 '랜드마크 + 구/시' 수준으로 적었다(기사에게 보여주기 충분한 수준).
"""

L = {
"pkg-danang": """
1.1|Sân bay Quốc tế Đà Nẵng|Sân bay Quốc tế Đà Nẵng, Hải Châu, Đà Nẵng
1.2|Khách sạn gần biển Mỹ Khê|Đường Võ Nguyên Giáp, Sơn Trà, Đà Nẵng
2.0|Bà Nà Hills|Hòa Ninh, Hòa Vang, Đà Nẵng
2.1|Cầu Vàng - Bà Nà Hills|Bà Nà Hills, Hòa Ninh, Hòa Vang, Đà Nẵng
2.2|Nhà hàng buffet Bà Nà Hills|Bà Nà Hills, Hòa Vang, Đà Nẵng
2.3|Nhà thờ Chính tòa Đà Nẵng (Nhà thờ Con Gà) · Chợ Hàn|156 Trần Phú, Hải Châu, Đà Nẵng
2.4|Hải sản biển Mỹ Khê|Đường Võ Nguyên Giáp, Sơn Trà, Đà Nẵng
3.0|Ngũ Hành Sơn|81 Huyền Trân Công Chúa, Ngũ Hành Sơn, Đà Nẵng
3.1|Rừng dừa Bảy Mẫu (thúng chai)|Cẩm Thanh, Hội An, Quảng Nam
3.2|Cao lầu · Bánh xèo Hội An|Phố cổ Hội An, Quảng Nam
3.3|Phố cổ Hội An · Chùa Cầu|Chùa Cầu, Nguyễn Thị Minh Khai, Hội An, Quảng Nam
3.4|Thả đèn hoa đăng sông Hoài|Bến sông Hoài, Bạch Đằng, Hội An, Quảng Nam
4.0|Khách sạn · Biển Mỹ Khê|Đường Võ Nguyên Giáp, Sơn Trà, Đà Nẵng
4.1|Phở · Lotte Mart Đà Nẵng|6 Nại Nam, Hải Châu, Đà Nẵng
4.2|Massage toàn thân|Hải Châu, Đà Nẵng
4.3|Sân bay Quốc tế Đà Nẵng|Sân bay Quốc tế Đà Nẵng, Hải Châu, Đà Nẵng
5.0|Sân bay Quốc tế Đà Nẵng|Sân bay Quốc tế Đà Nẵng, Hải Châu, Đà Nẵng
""",
"pkg-nhatrang": """
1.1|Sân bay Quốc tế Cam Ranh|Sân bay Cam Ranh, Cam Nghĩa, Cam Ranh, Khánh Hòa
2.0|Tháp Bà Ponagar|2 Tháng 4, Vĩnh Phước, Nha Trang, Khánh Hòa
2.1|Chùa Long Sơn|22 Đường 23 Tháng 10, Phương Sơn, Nha Trang, Khánh Hòa
2.2|Bún chả · Bánh mì|Trung tâm Nha Trang, Khánh Hòa
2.3|Tắm bùn I-Resort|Tổ 19 Thôn Xuân Ngọc, Vĩnh Ngọc, Nha Trang, Khánh Hòa
2.4|Chợ đêm Nha Trang · Hải sản|Trần Phú, Lộc Thọ, Nha Trang, Khánh Hòa
3.0|Tour 4 đảo · Hòn Mun|Cảng Cầu Đá, Vĩnh Nguyên, Nha Trang, Khánh Hòa
3.1|VinWonders Nha Trang|Đảo Hòn Tre, Vĩnh Nguyên, Nha Trang, Khánh Hòa
3.2|Nhạc nước VinWonders|Đảo Hòn Tre, Vĩnh Nguyên, Nha Trang, Khánh Hòa
4.0|Khách sạn · Biển Trần Phú|Đường Trần Phú, Nha Trang, Khánh Hòa
4.1|Cộng Cà Phê Nha Trang|Trần Phú, Lộc Thọ, Nha Trang, Khánh Hòa
4.2|Massage|Lộc Thọ, Nha Trang, Khánh Hòa
4.3|Sân bay Quốc tế Cam Ranh|Sân bay Cam Ranh, Cam Ranh, Khánh Hòa
5.0|Sân bay Quốc tế Cam Ranh|Sân bay Cam Ranh, Cam Ranh, Khánh Hòa
""",
"pkg-phuquoc": """
1.1|Sân bay Quốc tế Phú Quốc · Resort|Sân bay Phú Quốc, Dương Tơ, Phú Quốc, Kiên Giang
2.0|Cáp treo Hòn Thơm|Ga An Thới, Bãi Đất Đỏ, An Thới, Phú Quốc, Kiên Giang
2.1|Hải sản An Thới|An Thới, Phú Quốc, Kiên Giang
2.2|Sunset Town · Cầu Hôn|Sunset Town, An Thới, Phú Quốc, Kiên Giang
2.3|Chợ đêm Dương Đông|Bạch Đằng, Dương Đông, Phú Quốc, Kiên Giang
3.0|Vinpearl Safari Phú Quốc|Bãi Dài, Gành Dầu, Phú Quốc, Kiên Giang
3.1|Vườn tiêu · Nhà thùng nước mắm|Dương Đông, Phú Quốc, Kiên Giang
3.2|Bãi biển hoàng hôn|Bãi Trường, Dương Tơ, Phú Quốc, Kiên Giang
4.0|Resort|Bãi Trường, Dương Tơ, Phú Quốc, Kiên Giang
4.1|Massage|Dương Đông, Phú Quốc, Kiên Giang
4.2|Sân bay Quốc tế Phú Quốc|Sân bay Phú Quốc, Dương Tơ, Phú Quốc, Kiên Giang
5.0|Sân bay Quốc tế Phú Quốc|Sân bay Phú Quốc, Dương Tơ, Phú Quốc, Kiên Giang
""",
"pkg-bangkok-pattaya": """
1.1|ท่าอากาศยานสุวรรณภูมิ · โรงแรม|ท่าอากาศยานสุวรรณภูมิ อำเภอบางพลี จังหวัดสมุทรปราการ
2.0|พระบรมมหาราชวัง · วัดพระแก้ว|ถนนหน้าพระลาน แขวงพระบรมมหาราชวัง เขตพระนคร กรุงเทพฯ
2.1|วัดโพธิ์|2 ถนนสนามไชย แขวงพระบรมมหาราชวัง เขตพระนคร กรุงเทพฯ
2.2|ผัดไทย · ต้มยำกุ้ง|เขตพระนคร กรุงเทพฯ
2.3|วัดอรุณราชวราราม|158 ถนนวังเดิม แขวงวัดอรุณ เขตบางกอกใหญ่ กรุงเทพฯ
2.4|ล่องเรือแม่น้ำเจ้าพระยา (ดินเนอร์)|ท่าเรือเอเชียทีค ถนนเจริญกรุง เขตบางคอแหลม กรุงเทพฯ
3.0|พัทยา|เมืองพัทยา จังหวัดชลบุรี
3.1|เกาะล้าน|ท่าเรือแหลมบาลีฮาย พัทยาใต้ จังหวัดชลบุรี
3.2|ร้านอาหารทะเล พัทยา|ถนนเลียบชายหาดพัทยา จังหวัดชลบุรี
3.3|อัลคาซ่า คาบาเร่ต์ โชว์|78/14 ถนนพัทยาสาย 2 เมืองพัทยา จังหวัดชลบุรี
4.0|ตลาดน้ำดำเนินสะดวก|อำเภอดำเนินสะดวก จังหวัดราชบุรี
4.1|ไอคอนสยาม|299 ถนนเจริญนคร แขวงคลองต้นไทร เขตคลองสาน กรุงเทพฯ
4.2|นวดแผนไทย|เขตคลองสาน กรุงเทพฯ
4.3|ท่าอากาศยานสุวรรณภูมิ|ท่าอากาศยานสุวรรณภูมิ อำเภอบางพลี จังหวัดสมุทรปราการ
5.0|ท่าอากาศยานสุวรรณภูมิ|ท่าอากาศยานสุวรรณภูมิ อำเภอบางพลี จังหวัดสมุทรปราการ
""",
"pkg-cebu": """
1.1|Mactan-Cebu International Airport · Resort|Lapu-Lapu City, Cebu, Philippines
2.0|Island Hopping (Nalusuan · Hilutungan)|Maribago Port, Lapu-Lapu City, Cebu
2.1|Seafood BBQ on boat|Maribago, Lapu-Lapu City, Cebu
2.2|Resort|Mactan Island, Lapu-Lapu City, Cebu
2.3|Lechon (Zubuchon)|Cebu City, Cebu
3.0|Magellan's Cross · Basilica del Santo Niño|P. Burgos St, Cebu City, Cebu
3.1|Fort San Pedro|A. Pigafetta St, Cebu City, Cebu
3.2|Filipino restaurant|Cebu City, Cebu
3.3|SM Seaside City Cebu|South Road Properties, Cebu City, Cebu
3.4|Full body massage|Mactan, Lapu-Lapu City, Cebu
4.0|Resort|Mactan Island, Lapu-Lapu City, Cebu
4.1|Mactan-Cebu International Airport|Lapu-Lapu City, Cebu, Philippines
5.0|Mactan-Cebu International Airport|Lapu-Lapu City, Cebu, Philippines
""",
"pkg-osaka-kyoto": """
1.1|関西国際空港|大阪府泉佐野市泉州空港北1
1.2|大阪城公園|大阪府大阪市中央区大阪城1-1
1.3|道頓堀 · 心斎橋|大阪府大阪市中央区道頓堀1丁目
1.4|ホテル (難波)|大阪府大阪市中央区難波
2.0|伏見稲荷大社|京都府京都市伏見区深草藪之内町68
2.1|清水寺|京都府京都市東山区清水1-294
2.2|産寧坂 · 湯豆腐|京都府京都市東山区清水2丁目
2.3|祇園 · 花見小路|京都府京都市東山区祇園町南側
2.4|大阪 · 夕食|大阪府大阪市中央区難波
3.0|東大寺|奈良県奈良市雑司町406-1
3.1|奈良公園|奈良県奈良市登大路町
3.2|大阪 · 昼食|大阪府大阪市北区梅田
3.3|梅田 · ドラッグストア|大阪府大阪市北区梅田
4.0|りんくうプレミアム・アウトレット|大阪府泉佐野市りんくう往来南3-28
4.1|関西国際空港|大阪府泉佐野市泉州空港北1
""",
"pkg-fukuoka": """
1.1|福岡空港|福岡県福岡市博多区大字下臼井778-1
1.2|湯の坪街道 · 金鱗湖|大分県由布市湯布院町川上
1.3|由布院温泉 旅館|大分県由布市湯布院町
2.0|別府 海地獄|大分県別府市鉄輪559-1
2.1|地獄蒸し工房 鉄輪|大分県別府市風呂本5組
2.2|太宰府天満宮|福岡県太宰府市宰府4-7-1
2.3|中洲屋台|福岡県福岡市博多区中洲1丁目
3.0|キャナルシティ博多|福岡県福岡市博多区住吉1-2
3.1|福岡空港|福岡県福岡市博多区大字下臼井778-1
""",
"pkg-hokkaido": """
1.1|新千歳空港|北海道千歳市美々
1.2|大通公園 · 札幌市時計台|北海道札幌市中央区北1条西2丁目
1.3|ジンギスカン|北海道札幌市中央区すすきの
2.0|美瑛町|北海道上川郡美瑛町
2.1|青い池|北海道上川郡美瑛町白金
2.2|美瑛カレー|北海道上川郡美瑛町本町
2.3|パッチワークの路 · ケンとメリーの木|北海道上川郡美瑛町大久保協生
2.4|温泉ホテル|北海道上川郡美瑛町白金温泉
3.0|小樽運河|北海道小樽市港町5
3.1|海鮮丼|北海道小樽市稲穂3丁目 三角市場
3.2|小樽オルゴール堂 · ルタオ|北海道小樽市住吉町4-1
3.3|すすきの · 札幌ラーメン横丁|北海道札幌市中央区南5条西3丁目
4.0|新千歳空港|北海道千歳市美々
4.1|新千歳空港|北海道千歳市美々
""",
"pkg-zhangjiajie": """
1.1|张家界荷花国际机场|湖南省张家界市永定区荷花机场
1.2|张家界 酒店|湖南省张家界市永定区
2.0|天门山索道|湖南省张家界市永定区官黎坪大庸府城 天门山索道下站
2.1|鬼谷栈道 · 玻璃栈道|湖南省张家界市永定区天门山国家森林公园
2.2|天门山 午餐|湖南省张家界市永定区
2.3|天门洞|湖南省张家界市永定区天门山国家森林公园
2.4|天门狐仙|湖南省张家界市永定区天门山景区
3.0|百龙天梯|湖南省张家界市武陵源区百龙天梯
3.1|袁家界 · 天下第一桥|湖南省张家界市武陵源区袁家界
3.2|武陵源 午餐|湖南省张家界市武陵源区
3.3|天子山 · 贺龙公园|湖南省张家界市武陵源区天子山
3.4|足疗|湖南省张家界市武陵源区
4.0|张家界大峡谷玻璃桥|湖南省张家界市慈利县三官寺乡
4.1|午餐|湖南省张家界市武陵源区
4.2|黄龙洞|湖南省张家界市武陵源区索溪峪
5.0|张家界荷花国际机场|湖南省张家界市永定区荷花机场
""",
"pkg-shanghai": """
1.1|上海浦东国际机场|上海市浦东新区启航路900号
1.2|豫园|上海市黄浦区福佑路168号
1.3|新天地|上海市黄浦区太仓路181弄
1.4|外滩 · 黄浦江游船|上海市黄浦区中山东一路
2.0|杭州|浙江省杭州市
2.1|西湖游船|浙江省杭州市西湖区西湖
2.2|东坡肉 午餐|浙江省杭州市西湖区
2.3|龙井村|浙江省杭州市西湖区龙井村
2.4|宋城千古情|浙江省杭州市西湖区之江路148号
3.0|苏州|江苏省苏州市
3.1|拙政园|江苏省苏州市姑苏区东北街178号
3.2|苏州 午餐|江苏省苏州市姑苏区
3.3|山塘街|江苏省苏州市姑苏区山塘街
3.4|东方明珠|上海市浦东新区世纪大道1号
4.0|上海浦东国际机场|上海市浦东新区启航路900号
""",
"pkg-taipei": """
1.1|臺灣桃園國際機場|桃園市大園區航站南路9號
1.2|中正紀念堂|臺北市中正區中山南路21號
1.3|士林夜市|臺北市士林區基河路101號
2.0|野柳地質公園|新北市萬里區港東路167-1號
2.1|十分老街 天燈|新北市平溪區十分街
2.2|金瓜石 礦工便當|新北市瑞芳區金光路8號
2.3|九份老街|新北市瑞芳區基山街
3.0|國立故宮博物院|臺北市士林區至善路二段221號
3.1|鼎泰豐 信義店|臺北市大安區信義路二段194號
3.2|台北101觀景台|臺北市信義區信義路五段7號
3.3|龍山寺 · 腳底按摩|臺北市萬華區廣州街211號
4.0|鳳梨酥 伴手禮|臺北市中山區
4.1|臺灣桃園國際機場|桃園市大園區航站南路9號
""",
"pkg-guam": """
1.1|Antonio B. Won Pat International Airport · Hotel|Tamuning, Guam 96913
2.0|Two Lovers Point|Puntan Dos Amantes, Tamuning, Guam
2.1|Plaza de España · Dulce Nombre de Maria Cathedral|Hagåtña, Guam
2.2|Chamorro BBQ|Hagåtña, Guam
2.3|Fort Nuestra Señora de la Soledad|Umatac, Guam
3.0|Tumon Beach · Ypao Beach|Tumon, Tamuning, Guam
3.1|Burger restaurant|Pale San Vitores Rd, Tumon, Guam
3.2|Micronesia Mall · Guam Premier Outlets|1088 W Marine Corps Dr, Dededo, Guam
3.3|Sunset Dinner Show|Tumon, Guam
4.0|Hotel|Tumon, Tamuning, Guam
4.1|Kmart Guam|404 N Marine Corps Dr, Tamuning, Guam
4.2|Antonio B. Won Pat International Airport|Tamuning, Guam 96913
""",
"pkg-kotakinabalu": """
1.1|Lapangan Terbang Antarabangsa Kota Kinabalu · Resort|Jalan Kepayan, Kota Kinabalu, Sabah
2.0|Taman Tunku Abdul Rahman (Pulau Manukan · Sapi)|Jesselton Point, Kota Kinabalu, Sabah
2.1|BBQ di pulau|Pulau Manukan, Kota Kinabalu, Sabah
2.2|Tanjung Aru Beach|Tanjung Aru, Kota Kinabalu, Sabah
2.3|Pasar Malam Filipina|Jalan Tun Fuad Stephens, Kota Kinabalu, Sabah
3.0|Resort|Kota Kinabalu, Sabah
3.1|Klias|Klias, Beaufort, Sabah
3.2|Klias River Cruise|Sungai Klias, Beaufort, Sabah
3.3|Klias Firefly · makan malam|Sungai Klias, Beaufort, Sabah
4.0|Masjid Bandaraya Kota Kinabalu|Jalan Pasir, Likas, Kota Kinabalu, Sabah
4.1|Imago Shopping Mall|KK Times Square, Off Coastal Highway, Kota Kinabalu, Sabah
4.2|Lapangan Terbang Antarabangsa Kota Kinabalu|Jalan Kepayan, Kota Kinabalu, Sabah
""",
"pkg-bali": """
1.1|Bandara Internasional I Gusti Ngurah Rai|Tuban, Kuta, Badung, Bali
1.2|Resort|Nusa Dua, Badung, Bali
2.0|Tegallalang Rice Terrace|Jl. Raya Tegallalang, Tegallalang, Gianyar, Bali
2.1|Bebek Bengil (Dirty Duck)|Jl. Hanoman, Padang Tegal, Ubud, Gianyar, Bali
2.2|Monkey Forest · Pasar Ubud|Jl. Monkey Forest, Ubud, Gianyar, Bali
2.3|Puri Saren Agung Ubud|Jl. Raya Ubud, Ubud, Gianyar, Bali
3.0|Resort|Nusa Dua, Badung, Bali
3.1|Pura Tanah Lot|Beraban, Kediri, Tabanan, Bali
3.2|Pura Luhur Uluwatu · Tari Kecak|Pecatu, Kuta Selatan, Badung, Bali
3.3|Jimbaran Seafood|Pantai Jimbaran, Kuta Selatan, Badung, Bali
4.0|Resort|Nusa Dua, Badung, Bali
4.1|Balinese Spa|Kuta, Badung, Bali
4.2|Toko oleh-oleh (Kopi Luwak)|Kuta, Badung, Bali
4.3|Bandara Internasional I Gusti Ngurah Rai|Tuban, Kuta, Badung, Bali
""",
"pkg-west-europe": """
1.1|Aéroport Paris-Charles de Gaulle|95700 Roissy-en-France, France
1.2|Hôtel (Paris)|Paris, France
2.0|Musée du Louvre|Rue de Rivoli, 75001 Paris, France
2.1|Restaurant français|75001 Paris, France
2.2|Arc de Triomphe · Champs-Élysées|Place Charles de Gaulle, 75008 Paris, France
2.3|Tour Eiffel · Croisière sur la Seine|Champ de Mars, 5 Av. Anatole France, 75007 Paris, France
3.0|Château de Versailles|Place d'Armes, 78000 Versailles, France
3.1|Montmartre · Sacré-Cœur|35 Rue du Chevalier de la Barre, 75018 Paris, France
3.2|Escargots (dîner)|Paris, France
4.0|Gare de Lyon (TGV)|Place Louis-Armand, 75012 Paris, France
4.1|Interlaken|3800 Interlaken, Schweiz
4.2|Fondue (Abendessen)|Interlaken, Schweiz
5.0|Jungfraubahn (Kleine Scheidegg)|3823 Kleine Scheidegg, Schweiz
5.1|Sphinx Jungfraujoch|3801 Jungfraujoch, Schweiz
5.2|Kapellbrücke · Löwendenkmal|Kapellbrücke, 6002 Luzern, Schweiz
6.0|Duomo di Milano|Piazza del Duomo, 20122 Milano, Italia
6.1|Venezia|Venezia, Italia
6.2|Hotel (Venezia Mestre)|Mestre, Venezia, Italia
7.0|Piazza San Marco · Ponte dei Sospiri|Piazza San Marco, 30124 Venezia, Italia
7.1|Gondola|Bacino Orseolo, San Marco, 30124 Venezia, Italia
7.2|Duomo di Firenze · Piazzale Michelangelo|Piazza del Duomo, 50122 Firenze, Italia
7.3|Bistecca alla fiorentina|Firenze, Italia
8.0|Musei Vaticani · Basilica di San Pietro|Viale Vaticano, 00165 Roma, Italia
8.1|Colosseo · Foro Romano|Piazza del Colosseo, 1, 00184 Roma, Italia
8.2|Fontana di Trevi · Scalinata di Trinità dei Monti|Piazza di Trevi, 00187 Roma, Italia
9.0|Aeroporto di Roma-Fiumicino|Via dell'Aeroporto di Fiumicino, 00054 Fiumicino, Italia
""",
"pkg-east-europe": """
1.1|Letiště Václava Havla Praha|Aviatická, 161 08 Praha 6, Česko
1.2|Hotel (Praha)|Praha, Česko
2.0|Pražský hrad · Katedrála sv. Víta|Hradčany, 119 08 Praha 1, Česko
2.1|Vepřové koleno (oběd)|Praha 1, Česko
2.2|Karlův most · Staroměstské náměstí · Orloj|Staroměstské nám., 110 00 Praha 1, Česko
2.3|Vltava (noční pohled)|Smetanovo nábř., Praha 1, Česko
3.0|Český Krumlov|381 01 Český Krumlov, Česko
3.1|Zámek Český Krumlov|Zámek 59, 381 01 Český Krumlov, Česko
4.0|Mirabellgarten · Mozarts Geburtshaus|Mirabellplatz, 5020 Salzburg, Österreich
4.1|Hallstatt|4830 Hallstatt, Österreich
5.0|Schloss Schönbrunn|Schönbrunner Schloßstraße 47, 1130 Wien, Österreich
5.1|Wiener Schnitzel (Mittagessen)|1010 Wien, Österreich
5.2|Oberes Belvedere|Prinz-Eugen-Straße 27, 1030 Wien, Österreich
5.3|Stephansdom · Kärntner Straße|Stephansplatz 3, 1010 Wien, Österreich
6.0|Staré Mesto Bratislava|Hlavné námestie, 811 01 Bratislava, Slovensko
6.1|Budapest|Budapest, Magyarország
6.2|Dunai hajózás (esti)|Vigadó tér, 1051 Budapest, Magyarország
7.0|Halászbástya · Mátyás-templom|Szentháromság tér, 1014 Budapest, Magyarország
7.1|Gulyás (ebéd)|Budapest, Magyarország
7.2|Országház · Hősök tere|Kossuth Lajos tér 1-3, 1055 Budapest, Magyarország
7.3|Széchenyi fürdő|Állatkerti krt. 9-11, 1146 Budapest, Magyarország
8.0|Budapest Liszt Ferenc Nemzetközi Repülőtér|1185 Budapest, Magyarország
""",
"trip-malaysia-2026": """
1.0|Lapangan Terbang Antarabangsa Kuala Lumpur (KLIA)|KLIA, 64000 Sepang, Selangor
1.1|Mont Kiara (Grab)|Mont Kiara, 50480 Kuala Lumpur
1.2|Hyatt House Kuala Lumpur, Mont Kiara|1 Jalan Kiara, Mont Kiara, 50480 Kuala Lumpur
1.3|Madam Kwan's|Kuala Lumpur
2.0|Dataran Merdeka|Jalan Raja, 50050 Kuala Lumpur
2.1|Kwai Chai Hong 鬼仔巷|Lorong Panggung, Chinatown, 50000 Kuala Lumpur
2.2|Durich 榴瑞|Kuala Lumpur
3.0|Batu Caves|Gombak, 68100 Batu Caves, Selangor
3.1|Muzium Kesenian Islam · Masjid Negara|Jalan Lembah Perdana, 50480 Kuala Lumpur
3.2|Menara Berkembar Petronas (KLCC)|Kuala Lumpur City Centre, 50088 Kuala Lumpur
4.0|Lapangan Terbang Sultan Abdul Aziz Shah (Subang)|47200 Subang, Selangor
4.1|Hotel George Town|George Town, 10200 Pulau Pinang
4.2|Chew Jetty 姓周桥|Pengkalan Weld, George Town, 10300 Pulau Pinang
4.3|Masakan Nyonya|George Town, Pulau Pinang
5.0|Kek Lok Si 极乐寺|Air Itam, 11500 Pulau Pinang
5.1|Little India Penang|Lebuh Queen, George Town, 10200 Pulau Pinang
5.2|Pertunjukan dron · Pasar malam|George Town, Pulau Pinang
6.0|Ah Soon Kor Hokkien Mee 亚顺哥福建面|George Town, Pulau Pinang
6.1|Lapangan Terbang Antarabangsa Pulau Pinang|11900 Bayan Lepas, Pulau Pinang
6.2|Makan malam bersama kawan|Kuala Lumpur
7.0|Chinatown Kuala Lumpur (Petaling Street)|Jalan Petaling, 50000 Kuala Lumpur
7.1|Pik Wah Bar & Cafe 碧华|Chinatown, 50000 Kuala Lumpur
7.2|Durich 榴瑞|Kuala Lumpur
7.3|Lapangan Terbang Antarabangsa Kuala Lumpur (KLIA)|KLIA, 64000 Sepang, Selangor
""",
"trip-galilee-holyland": """
2.0|שייט בכנרת (ים כנרת)|נמל טבריה, טבריה, ישראל
2.1|כפר נחום · הר האושר|כפר נחום, ישראל
3.0|מעבר גבול|מעבר גבול, ישראל
4.0|ויה דולורוזה|ויה דולורוזה, העיר העתיקה, ירושלים
4.1|שער שכם|שער שכם, העיר העתיקה, ירושלים
""",
"trip-saga-visiontrip-2027": """
1.1|Letiště Václava Havla Praha · Staré Město|Aviatická, 161 08 Praha 6, Česko
2.0|Pražský hrad · Katedrála sv. Víta|Hradčany, 119 08 Praha 1, Česko
2.1|Karlův most · Staroměstské náměstí|Staroměstské nám., 110 00 Praha 1, Česko
2.2|Dresden|Dresden, Deutschland
3.0|Schlosskirche · Lutherhaus Wittenberg|Schlossplatz 1, 06886 Lutherstadt Wittenberg, Deutschland
3.1|Luthers Sterbehaus|Andreaskirchplatz 7, 06295 Lutherstadt Eisleben, Deutschland
4.0|Wartburg|Auf der Wartburg 1, 99817 Eisenach, Deutschland
4.1|Römerberg|Römerberg, 60311 Frankfurt am Main, Deutschland
5.0|Lutherdenkmal Worms|Lutherring, 67547 Worms, Deutschland
5.1|Heidelberger Schloss · Heiliggeistkirche|Schlosshof 1, 69117 Heidelberg, Deutschland
5.2|Raststätte|Autobahn, Deutschland
5.3|Kölner Dom|Domkloster 4, 50667 Köln, Deutschland
6.0|Zaanse Schans|Schansend 7, 1509 AW Zaandam, Nederland
6.1|Hotel (Amsterdam)|Amsterdam, Nederland
7.0|De Dam · grachten|Dam, 1012 JS Amsterdam, Nederland
7.1|Rijksmuseum|Museumstraat 1, 1071 XX Amsterdam, Nederland
8.0|Vredespaleis · Yi Jun Peace Museum|Carnegieplein 2, 2517 KJ Den Haag, Nederland
8.1|Luchthaven Schiphol|Evert van de Beekstraat 202, 1118 CP Schiphol, Nederland
""",
"trip-saga-nagasaki-2027": """
1.1|長崎空港 · ホテル|長崎県大村市箕島町593
2.0|大浦天主堂|長崎県長崎市南山手町5-3
3.0|長崎市|長崎県長崎市
4.0|長崎市|長崎県長崎市
5.0|長崎市|長崎県長崎市
6.0|長崎空港|長崎県大村市箕島町593
""",
}

# 기사에게 하는 말 (현지어)
DRIVER = {
    "vi": "Làm ơn chở tôi đến:", "th": "กรุณาไปส่งที่:", "ja": "すみません、ここまでお願いします。",
    "zh-cn": "师傅，您好！请带我去：", "zh-tw": "司機您好，請載我到：", "ms": "Tolong hantar saya ke:",
    "id": "Tolong antar saya ke:", "fr": "Bonjour, emmenez-moi ici, s'il vous plaît :",
    "de": "Bitte bringen Sie mich hierhin:", "it": "Per favore, mi porti qui:", "cs": "Prosím, odvezte mě sem:",
    "hu": "Kérem, vigyen ide:", "sk": "Prosím, odvezte ma sem:", "nl": "Wilt u mij hierheen brengen?",
    "he": "בבקשה קח אותי לכאן:", "en": "Please take me to:",
}
