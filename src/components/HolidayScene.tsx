'use client';

import { useEffect, useState } from 'react';

const start = Date.parse('2026-12-20T00:00:00+09:00');
const newYear = Date.parse('2027-01-01T00:00:00+09:00');
const end = Date.parse('2027-01-16T00:00:00+09:00');

export function useSunrise() {
  const [edition, setEdition] = useState('');
  useEffect(() => {
    let timer: number;
    function refresh() {
      clearTimeout(timer);
      const now = Date.now();
      setEdition(now < start || now >= end ? '' :
        now < newYear ? 'GOODBYE 2026 · WELCOME 2027' : 'HAPPY NEW YEAR 2027');
      const next = [start, newYear, end].find(t => t > now);
      if (next) timer = window.setTimeout(refresh, Math.min(next - now, 86400000));
    }
    refresh();
    window.addEventListener('pageshow', refresh);
    document.addEventListener('visibilitychange', refresh);
    return () => {
      clearTimeout(timer);
      window.removeEventListener('pageshow', refresh);
      document.removeEventListener('visibilitychange', refresh);
    };
  }, []);
  return edition;
}

export function HolidayScene() {
  return (
    <figure className="kh-scene">
      <img src={import.meta.env.BASE_URL + "assets/pics/trip-sunrise.webp"} alt="디아니 해변 야자수 사이로 떠오르는 태양" fetchPriority="high" />
      <figcaption>
        <span>케냐 디아니 해변</span>
        <a href="https://commons.wikimedia.org/wiki/File:Sunrise_in_Diani.jpg" target="_blank" rel="noopener noreferrer" aria-label="사진 원본과 이용 조건 · DSH25 · CC BY-SA 4.0">DSH25 · CC BY-SA 4.0 ↗</a>
      </figcaption>
    </figure>
  );
}
