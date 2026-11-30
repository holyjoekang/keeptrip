/** 현지어 이름·주소로 언어를 추정해 기사에게 할 말을 고른다 */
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
