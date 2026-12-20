# js/menu.js 생성: 메뉴 목록은 site_data.py에서 가져와요. 실행: python3 tools/build_menu.py
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from site_data import *
ABOUT = [("인사말 · 비전", "greeting.html"), ("대학과 의료재단", "structure.html"), ("온마루 그룹", "group.html"), ("연구 · 임상시험", "research.html"),
         ("교육", "education.html"), ("소식 · 공지", "news.html"), ("후원 · 자원봉사", "give.html"), ("직업 인터뷰", "interview.html"), ("채용", "careers.html")]
KIDS = [("병원 미리 보기", "tour.html"), ("그림책 · 영상", "books.html"), ("10대 공간", "teens.html"), ("병원학교", "school.html")]
HEALTH = [("질환백과", "diseases.html"), ("성장 · 발달", "growth.html"), ("예방접종", "vaccines.html"), ("응급 상황 대처", "emergency.html"),
          ("마음건강 자료", "mind.html"), ("건강 영상", "videos.html"), ("보호자 칼럼", "column.html")]
SECTIONS = [("진료 안내", "first-visit.html", CARE_LNB), ("진료과·센터", "dept-ped.html", DEPT_LNB), ("의료진", "doctor-find.html", DOC_LNB),
            ("보호자 안내", "prepare.html", GUARD_LNB), ("아이와 함께", "tour.html", KIDS), ("건강정보", "diseases.html", HEALTH), ("새봄 소개", "greeting.html", ABOUT)]
M = [{"t": t, "h": h, "c": [[a, b] for a, b in c]} for t, h, c in SECTIONS]
# 검색 색인: 메뉴 + 의료진 + 푸터 페이지
S = [[a, b, t] for t, h, c in SECTIONS for a, b in c]
S += [[f"{d[1]} {d[5].split(' ')[0]}", d[0], f"{d[3]} {d[6]} {' '.join(d[8])}"] for d in DOCTORS]
S += [["진료협력", "referral.html", "의뢰 회송"], ["내 아이 차트", "mychart.html", "차트 결과 기록"], ["개인정보 처리방침", "privacy.html", ""],
      ["환자 권리와 의무", "rights.html", ""], ["웹 접근성", "accessibility.html", ""], ["소아응급실 24시간", "er.html", "응급 119 열 경련"]]
seen = set(); S2 = []
for x in S:
    if (x[0], x[1]) not in seen:
        seen.add((x[0], x[1])); S2.append(x)
JS = open(os.path.join(HERE, "menu_tpl.js"), encoding="utf-8").read()
JS = JS.replace("__M__", json.dumps(M, ensure_ascii=False)).replace("__S__", json.dumps(S2, ensure_ascii=False))
open(os.path.join(ROOT, "js", "menu.js"), "w", encoding="utf-8").write(JS)
print("menu.js", len(M), "sections", len(S2), "search items")
