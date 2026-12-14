import { useEffect, useRef } from 'react';

/** A shared, local scene with cleanup when the user opens an itinerary. */
export function HolidayScene() {
  const sceneRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const element = sceneRef.current;
    if (!element) return;
    let active = true;
    let dispose: (() => void) | undefined;
    const moduleUrl = `${import.meta.env.BASE_URL}assets/js/holiday-3d.js?v=20261214`;

    import(/* @vite-ignore */ moduleUrl)
      .then((module) => {
        if (active && element.isConnected) {
          dispose = module.mountHolidayScene(element, { variant: 'trip' });
        }
      })
      .catch(() => { /* Keep the illustrated winter scene if WebGL is unavailable. */ });

    return () => { active = false; dispose?.(); };
  }, []);

  return (
    <div ref={sceneRef} className="kh-scene" data-holiday-scene="trip" role="group" aria-label="크리스마스 트리와 여행 선물로 꾸민 KeepTrip 겨울 마을">
      <div className="kh-fallback" aria-hidden="true">
        <span className="kh-fallback-star">✦</span>
        <span className="kh-fallback-tree" />
        <span className="kh-fallback-gift" />
        <span className="kh-fallback-snow" />
      </div>
    </div>
  );
}
