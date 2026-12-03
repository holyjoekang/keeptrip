import catalog from '../data/guideCatalog.json';
import type { ItineraryStop } from '../types/travel';
import type { SpotGuide } from './spotGuide';

const matches = (stop: ItineraryStop) => catalog.filter(e => stop.title.includes(e.keyword)).slice(0, 3);
const wikiUrl = (title: string) => 'https://en.wikipedia.org/wiki/' + encodeURIComponent(title.replace(/ /g, '_'));
const categoryTips: Record<string, [string, string]> = {
  sightseeing: ['관람 동선과 집결 장소를 먼저 확인하고, 안내판과 건축·자연의 특징을 살펴보세요.', '입장 조건·휴관일·촬영 가능 여부는 방문 직전 확인하세요.'],
  food: ['대표 메뉴와 식재료를 확인하고 일행과 나누어 맛보세요.', '알레르기와 추가 주문 비용을 확인하세요. 식당이 미정이면 현지 안내에 따르세요.'],
  hotel: ['예약명, 체크인 시간, 객실 배정 및 다음 출발 장소를 확인하세요.', '숙소가 확정되지 않은 경우 특정 시설 사진이나 주소로 오인하지 마세요.'],
  flight: ['항공권의 공항·터미널·탑승 시각과 수하물 조건을 확인하세요.', '항공사와 공항의 실제 운항 안내를 우선하세요.'],
  transit: ['탑승 위치, 이동 시간, 일행과 다시 만날 장소를 확인하세요.', '교통 상황에 따라 일정이 변경될 수 있습니다.'],
};
export function supplementalGuide(stop: ItineraryStop): SpotGuide {
  const entries = matches(stop);
  const [tip, caution] = categoryTips[stop.category || ''] || categoryTips.sightseeing;
  const summary = entries.map(e => e.summary).filter(Boolean).join(' ');
  const sources = entries.map(e => ({ label: '관련 자료(영문) · ' + e.keyword, url: wikiUrl(e.article) }));
  if (stop.title.includes('호이안 구시가지')) sources.unshift({ label: 'UNESCO · 호이안 고도', url: 'https://whc.unesco.org/en/list/948' });
  if (stop.title.includes('역사 유적지 체험')) sources.unshift({ label: 'UNESCO · 경주 역사유적지구', url: 'https://whc.unesco.org/en/list/976' });
  if (stop.address) sources.push({ label: '지도에서 위치 확인', url: 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(stop.address) });
  return {
    name: stop.title, localName: stop.localName || '', address: stop.address || '',
    summary: stop.docent?.summary || summary || stop.description || '세부 내용은 일정 확정 후 안내합니다.',
    info: [...(stop.time && stop.time !== '-' ? [{label:'일정 시각',value:stop.time}] : []),
      ...(stop.docent?.recommendedDuration ? [{label:'권장 체류',value:stop.docent.recommendedDuration}] : []),
      ...(stop.localName ? [{label:'현지 명칭',value:stop.localName}] : [])],
    good: stop.docent?.mustSeePoints?.length ? stop.docent.mustSeePoints : [tip],
    caution: [caution], sources, photos: [],
    photoNote: '관련 장소·음식·행사의 참고 이미지 (이번 여행에서 촬영한 사진 아님)',
  };
}
type WikiPage = { title: string; missing?: boolean; pageimage?: string };
type ImageInfo = { thumburl?: string; descriptionurl?: string; mediatype?: string; extmetadata?: Record<string,{value?:string}> };
async function api<T>(domain: string, params: Record<string,string>): Promise<T> {
  const query = new URLSearchParams({ action:'query', format:'json', formatversion:'2', origin:'*', ...params });
  const response = await fetch('https://' + domain + '/w/api.php?' + query, { signal: AbortSignal.timeout(9000) });
  if (!response.ok) throw new Error('Wiki HTTP ' + response.status);
  return response.json();
}
const clean = (value: string) => new DOMParser().parseFromString(value,'text/html').body.textContent?.trim() || '';
const cache = new Map<string, Promise<SpotGuide['photos']>>();
async function articlePhoto(article: string): Promise<SpotGuide['photos']> {
  const data = await api<{query?:{pages?:WikiPage[]}}>('en.wikipedia.org', {titles:article, redirects:'1', prop:'pageimages', piprop:'name', pilicense:'free'});
  const page = data.query?.pages?.[0];
  if (!page || page.missing || !page.pageimage) return [];
  const commons = await api<{query?:{pages?:{imageinfo?:ImageInfo[]}[]}}>('commons.wikimedia.org', {titles:'File:' + page.pageimage, prop:'imageinfo', iiprop:'url|extmetadata|mediatype', iiurlwidth:'960'});
  const image = commons.query?.pages?.[0]?.imageinfo?.[0];
  const meta = image?.extmetadata;
  const license = clean(meta?.LicenseShortName?.value || '');
  const author = clean(meta?.Artist?.value || '');
  if (!image?.thumburl || !image.descriptionurl || image.mediatype !== 'BITMAP' || !author || !/^(CC BY(?:-SA)?|CC0|Public domain|PDM)/i.test(license)) return [];
  return [{src:image.thumburl,page:image.descriptionurl,credit:author + ' · ' + license + ' · Wikimedia Commons'}];
}
export async function loadSupplementalPhotos(stop: ItineraryStop): Promise<SpotGuide['photos']> {
  const articles = [...new Set(matches(stop).map(e => e.article))];
  const results = await Promise.all(articles.map(article => {
    if (!cache.has(article)) cache.set(article,articlePhoto(article).catch(() => { cache.delete(article); return []; }));
    return cache.get(article)!;
  }));
  const photos = results.flat();
  return photos.filter((p,i) => photos.findIndex(x => x.src === p.src) === i);
}
