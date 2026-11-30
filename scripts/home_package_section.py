"""첫 화면: 내 일정 아래에 '베스트셀러 패키지' 섹션 (id가 pkg- 로 시작하는 일정)."""
from pathlib import Path
p = Path(__file__).resolve().parent.parent / "src/components/TripHome.tsx"
s = p.read_text(encoding="utf-8")
if "TripList" not in s:
    s = s.replace("export const TripHome: React.FC<TripHomeProps> = ({ trips, lastTripId, onEnterTrip, onOpenCustomModal }) => {",
                  "const TripList: React.FC<TripHomeProps & { section?: string }> = ({ trips, lastTripId, onEnterTrip, onOpenCustomModal, section }) => {", 1)
    s = s.replace('<div className="w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-5 md:pt-8 pb-16">',
                  '<div className={`w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 ${section ? \'pt-2 pb-16 border-t border-slate-200\' : \'pt-5 md:pt-8 pb-10\'}`}>', 1)
    a, b = s.index("      {/* Header */}"), s.index("      {/* Mobile: 아이콘 그리드 */}")
    s = s[:a] + "      {section ? (\n        <div className=\"pt-6 mb-5\">\n          <h2 className=\"text-lg md:text-2xl font-extrabold text-[#1E2856]\">{section}</h2>\n          <p className=\"text-xs md:text-sm text-slate-500 mt-1\">하나투어·모두투어 등 인기 패키지 동선 기준 · {trips.length}개 · 일정·준비·장소 해설까지 그대로 볼 수 있어요</p>\n        </div>\n      ) : (<>\n" + s[a:b] + "      </>)}\n\n" + s[b:]
    add = '        <button onClick={onOpenCustomModal} className="flex flex-col items-center text-center">'
    i = s.index(add); j = s.index("</button>", i) + len("</button>")
    s = s[:i] + "        {!section && (\n" + s[i:j] + "\n        )}" + s[j:]
    s = s.rstrip() + """

export const TripHome: React.FC<TripHomeProps> = (props) => {
  const isPkg = (t: TripData) => t.id.startsWith('pkg-');
  const pkgs = props.trips.filter(isPkg);
  return (
    <>
      <TripList {...props} trips={props.trips.filter((t) => !isPkg(t))} />
      {pkgs.length > 0 && <TripList {...props} trips={pkgs} section="국내외 베스트셀러 패키지" />}
    </>
  );
};
"""
    p.write_text(s, encoding="utf-8")
print("ok")
