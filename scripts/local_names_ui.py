"""해외 장소 현지어 병기 + 택시 화면 현지어 고정 (기사에게 하는 말도 현지어)."""
from pathlib import Path
R = Path(__file__).resolve().parent.parent
C = R / "src/components"

(R / "src/utils/localLang.ts").write_text(r"""/** 현지어 이름·주소로 언어를 추정해 기사에게 할 말을 고른다 */
const PHRASE: Record<string, string> = {
  ko: '기사님, 이곳으로 가 주세요', vi: 'Làm ơn chở tôi đến:', th: 'กรุณาไปส่งที่:', ja: 'すみません、ここまでお願いします。',
  'zh-cn': '师傅，您好！请带我去：', 'zh-tw': '司機您好，請載我到：', ms: 'Tolong hantar saya ke:', id: 'Tolong antar saya ke:',
  fr: "Bonjour, emmenez-moi ici, s'il vous plaît :", de: 'Bitte bringen Sie mich hierhin:', it: 'Per favore, mi porti qui:',
  cs: 'Prosím, odvezte mě sem:', sk: 'Prosím, odvezte ma sem:', hu: 'Kérem, vigyen ide:', nl: 'Wilt u mij hierheen brengen?',
  he: 'בבקשה קח אותי לכאן:', en: 'Please take me to:',
};
const COPY: Record<string, string> = { 'zh-cn': '중국어 주소 복사 · 디디/가오더 지도에 붙여넣기', ja: '일본어 주소 복사', vi: '베트남어 주소 복사 · 그랩에 붙여넣기', th: '태국어 주소 복사 · 그랩에 붙여넣기' };

export const detectLang = (local = '', address = ''): string => {
  const t = `${local} ${address}`;
  if (/[฀-๿]/.test(t)) return 'th';
  if (/[֐-׿]/.test(t)) return 'he';
  if (/[぀-ヿ]/.test(t) || /県|北海道|大阪府|京都府|東京都|丁目/.test(t)) return 'ja';
  if (/[臺區號]/.test(t)) return 'zh-tw';
  if (/[一-鿿]/.test(t) && !/[가-힣]/.test(local)) return 'zh-cn';
  if (/[가-힣]/.test(local)) return 'ko';
  if (/[ơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹđ]/i.test(t)) return 'vi';
  if (/Malaysia|Sabah|Selangor|Kuala Lumpur|Pulau Pinang|Lapangan Terbang/.test(t)) return 'ms';
  if (/Bali|Bandara|Pura /.test(t)) return 'id';
  if (/France/.test(t)) return 'fr';
  if (/Schweiz|Deutschland|Österreich/.test(t)) return 'de';
  if (/Italia/.test(t)) return 'it';
  if (/Česko/.test(t)) return 'cs';
  if (/Slovensko/.test(t)) return 'sk';
  if (/Magyarország/.test(t)) return 'hu';
  if (/Nederland/.test(t)) return 'nl';
  return 'en';
};
export const driverPhrase = (local?: string, address?: string) => PHRASE[detectLang(local, address)];
export const copyLabel = (local?: string, address?: string) => COPY[detectLang(local, address)] || '현지어 주소 복사';
""", encoding="utf-8")

def sub(f, pairs, imp=None):
    p = C / f; s = p.read_text(encoding="utf-8")
    if imp and imp not in s:
        i = s.index("\n", s.index("import { getT") if "import { getT" in s else s.index("import ")); s = s[:i+1] + imp + "\n" + s[i+1:]
    for a, b in pairs:
        if b in s: continue
        assert s.count(a) == 1, (f, a[:50]); s = s.replace(a, b)
    p.write_text(s, encoding="utf-8")

# 택시 모달: 현지어 이름·주소 우선, 기사에게 하는 말 현지어
sub("TaxiAddressModal.tsx", [
    ("{isChina ? '师傅，您好！请带我去：' : 'Driver, please take me to:'}", "{driverPhrase(localName, addressDetails)}"),
    ("<span>{copied ? '주소 복사됨' : '주소 복사'}</span>", "<span>{copied ? '주소 복사됨' : copyLabel(localName, addressDetails)}</span>"),
    ("""          <div className="text-xs text-slate-300 font-mono pt-2 border-t border-white/10 break-words">
            {addressDetails}
          </div>""", """          {addressDetails !== localName && (
          <div className="text-sm text-slate-200 pt-2 border-t border-white/10 break-words">
            {addressDetails}
          </div>
          )}
          <div className="text-[11px] text-slate-400">{spot.title}</div>"""),
], "import { driverPhrase, copyLabel } from '../utils/localLang';")

# 장소 상세: 기사 화면 문구 · 복사 버튼
sub("SpotDocentModal.tsx", [
    ("{/[가-힣]/.test(taxi.localName) ? '기사님, 이곳으로 가 주세요' : '师傅，您好！请带我去：'}", "{driverPhrase(taxi.localName, taxi.address)}"),
    ("{copied ? '복사됨 · 디디/가오더 지도에 붙여넣기' : '중국어 주소 복사'}", "{copied ? '복사됨' : copyLabel(taxi.localName, taxi.address)}"),
], "import { driverPhrase, copyLabel } from '../utils/localLang';")

# 일정 목록·상단 카드: 현지어 병기
sub("TodayScreen.tsx", [
    ("""                          {stop.title}
                        </span>""", """                          {stop.title}
                          {(() => { const l = getTaxiAddress(stop).localName; return l && l !== stop.title ? <span className="block text-[11px] font-medium text-slate-400 truncate">{l}</span> : null; })()}
                        </span>"""),
    ("""                    {featuredStop.title.replace(/\\(.*\\)/, '').trim()}
                  </h2>""", """                    {featuredStop.title.replace(/\\(.*\\)/, '').trim()}
                  </h2>
                  {getTaxiAddress(featuredStop).localName && (
                    <div className="text-sm font-bold text-[#EFA03D] mt-1 break-words">{getTaxiAddress(featuredStop).localName}</div>
                  )}"""),
], "import { getTaxiAddress } from '../utils/spotGuide';")
print("ok")

# 기사에게 하는 말은 대문자 변환 없이 그대로
p = C / "TaxiAddressModal.tsx"; s = p.read_text(encoding="utf-8")
p.write_text(s.replace('<div className="text-xs font-bold text-[#EFA03D] uppercase tracking-wider">\n            {driverPhrase', '<div className="text-sm font-bold text-[#EFA03D]">\n            {driverPhrase'), encoding="utf-8")
