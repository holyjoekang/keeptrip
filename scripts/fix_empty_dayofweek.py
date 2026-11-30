"""요일 없는 일정(패키지 '1일차')에서 빈 괄호 () 가 보이지 않게."""
from pathlib import Path
C = Path(__file__).resolve().parent.parent / "src/components"
R = {
 "DayByDayGuide.tsx": [("({day.dayOfWeek})", "{day.dayOfWeek && `(${day.dayOfWeek})`}"),
                       ("{activeDay.date} ({activeDay.dayOfWeek})", "{activeDay.date}{activeDay.dayOfWeek && ` (${activeDay.dayOfWeek})`}")],
 "TravelBlogStory.tsx": [("{day.date} ({day.dayOfWeek})", "{day.date}{day.dayOfWeek && ` (${day.dayOfWeek})`}")],
 "TodayScreen.tsx": [("{activeDay.date} ({activeDay.dayOfWeek})", "{activeDay.date}{activeDay.dayOfWeek && ` (${activeDay.dayOfWeek})`}"),
                     ("DAY {d.dayNumber} ({d.dayOfWeek})", "DAY {d.dayNumber}{d.dayOfWeek && ` (${d.dayOfWeek})`}")],
}
for f, pairs in R.items():
    p = C / f; s = p.read_text(encoding="utf-8")
    for a, b in pairs:
        s = s.replace(a, b)
    p.write_text(s, encoding="utf-8")
print("ok")
