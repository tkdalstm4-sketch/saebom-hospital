# (안내) 이 스크립트는 더 이상 쓰지 않아요. 사이트가 이 틀을 벗어나 직접 고쳐졌어요. 새 페이지는 tools/build_more.py, 메뉴는 tools/build_menu.py를 써요.
# 하위 페이지 생성 스크립트 (빌드 없이 배포하기 위해, 결과 HTML을 저장소에 같이 올려요)
# 실행: python3 tools/build_sub.py
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GNB = [("진료 안내", "first-visit.html"), ("진료과·센터", "dept.html"), ("의료진", "doctor.html"),
       ("보호자 안내", "prepare.html"), ("아이와 함께", "tour.html"), ("건강정보", "diseases.html"), ("새봄 소개", "greeting.html")]

HEAD = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:image" content="https://saebom-hospital.pages.dev/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<title>{title} | 새봄대학교병원</title>
<meta name="robots" content="noindex">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Dodum&family=Marcellus&display=swap">
<link rel="stylesheet" href="css/sub.css">
<script src="js/menu.js" defer></script>
{extra_css}
</head>
<body>
<div class="util"><div class="wrap">
  <div class="util-l"><span>대표전화 <b>1500-0000</b></span><a class="er-btn" href="index.html#er">소아응급 24시</a><a href="#">진료협력(의료인)</a></div>
  <div class="util-r"><a href="#">로그인</a><a href="#">내 아이 차트</a><a href="#">글자 크기 +</a><a href="#">EN</a></div>
</div></div>
<header><div class="wrap nav">
  <a class="logo" href="index.html"><img src="images/brand/saebom-hospital_horizontal_ko_color.svg" alt="새봄대학교병원" width="141" height="30"></a>
  <nav class="gnb" aria-label="주요 메뉴">{gnb}</nav>
  <div class="nav-r">
    <a class="pill" href="dept.html">마음건강센터</a>
    <a class="ico s" href="#" aria-label="검색"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg></a>
    <a class="ico" href="#" aria-label="전체 메뉴"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16"/></svg></a>
  </div>
</div></header>
<div class="sub-top"><div class="wrap">
  <nav class="crumb" aria-label="현재 위치"><a href="index.html">홈</a>{crumb}</nav>
  <div class="en">{en}</div>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
  <nav class="lnb" aria-label="하위 메뉴">{lnb}</nav>
</div></div>
<main class="page"><div class="wrap">
"""

FOOT = """
</div></main>
<footer><div class="wrap">
  <div class="f-top">
    <div><img class="f-logo" src="images/brand/saebom-hospital_horizontal_ko_white.svg" alt="새봄대학교병원" width="141" height="30">새봄대학교 · 온마루 의료재단 · 온마루 그룹<br>세종특별자치시 새봄대학로 18</div>
    <div class="f-call">대표전화<strong>1500-0000</strong><span class="er-line">소아응급실 24시간 044-000-0119</span></div>
  </div>
  <div class="f-links"><a href="#">개인정보 처리방침</a><a href="#">환자 권리와 의무</a><a href="#">웹 접근성</a><a href="#">진료협력</a><a href="careers.html">채용</a><a href="give.html">후원</a></div>
  <div class="f-group"><span>함께하는 곳</span><a class="slot logo-slot" href="group.html"><img src="images/brand/onmaru-group_horizontal_ko_white.svg" alt="온마루 그룹" height="18"></a><a class="slot" href="structure.html">새봄대학교</a><a class="slot" href="structure.html">온마루 의료재단</a></div>
</div></footer>
<nav class="tabbar" aria-label="빠른 메뉴">
  <a href="first-visit.html"><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg></i>예약</a><a href="doctor.html"><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="3.8"/><path d="M4.5 20.5c.9-4 3.9-6 7.5-6s6.6 2 7.5 6"/></svg></i>의료진</a><a class="er-t" href="index.html#er"><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg></i>응급</a><a href="#"><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20.5s-8-4.7-8-10.6A4.4 4.4 0 0 1 12 7.3a4.4 4.4 0 0 1 8 2.6c0 5.9-8 10.6-8 10.6z"/></svg></i>내 아이</a><a href="#"><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 7h15M4.5 12h15M4.5 17h15"/></svg></i>메뉴</a>
</nav>
{script}
</body>
</html>
"""


def page(fname, title, active, crumb, en, h1, lead, lnb, lnb_on, body, script="", extra_css=""):
    on = ' class="on"'
    gnb = "".join(f'<a href="{h}"{on if t == active else ""}>{t}</a>' for t, h in GNB)
    sec = dict(GNB)
    crumb_html = "".join((f'<a href="{sec[c]}">{c}</a>' if i == 0 and c in sec else f"<span>{c}</span>")
                         for i, c in enumerate(crumb))
    lnb_html = "".join((f'<a href="{h}"{on if t == lnb_on else ""}>{t}</a>' if h != "#"
                        else f'<span class="soon">{t}</span>') for t, h in lnb)
    html = HEAD.format(title=title, extra_css=extra_css, gnb=gnb, crumb=crumb_html, en=en, h1=h1,
                       lead=lead, lnb=lnb_html) + body + FOOT.format(script=script)
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", fname)


# ---------------------------------------------------------------- 1. 진료과
DEPT_LNB = [("소아청소년과", "#"), ("소아외과계", "#"), ("소아청소년정신과", "dept.html"), ("진료지원과", "#"),
            ("전문센터", "#"), ("질환·증상으로 찾기", "diseases.html")]

def doc_card(name, role, sp, days, link="doctor.html", img=None):
    d = "".join(f"<span>{x}</span>" for x in days)
    pic = (f'<img class="doc-pic" src="images/photos/{img}.webp" alt="{name}" loading="lazy">' if img
           else '<div class="ph"></div>')
    return f"""<article class="doc">{pic}<div class="b"><small>{role}</small><h3>{name}</h3><p>{sp}</p><div class="days">{d}</div><div class="btns"><a class="pri" href="{link}">자세히 보기</a><a href="#">진료예약</a></div></div></article>"""

dept_body = f"""
<!-- ① 과 소개 + 버튼 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div>
      <span class="no">① 과 소개</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">아이의 마음을, 아이의 말로 듣습니다</h2>
      <p style="margin-top:12px;color:var(--sub)">감정, 행동, 발달, 학교생활의 어려움을 아이와 보호자가 함께 진료받는 곳이에요. 마음건강센터와 함께 운영합니다.</p>
      <div class="btns" style="margin-top:24px"><a class="btn pri" href="#">진료예약</a><a class="btn" href="#docs">의료진 보기</a><a class="btn" href="#sched">진료시간표</a></div>
    </div>
    <div class="ph" style="height:300px;border-radius:var(--r)"></div>
  </div>
</section>

<!-- ② 이런 아이가 와요 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 주요 질환</span><h2>이런 아이가 와요</h2><p>누르면 질환 설명과 이 질환을 보는 의료진으로 이어져요.</p></div></div>
  <div class="chips"><a href="diseases.html">ADHD</a><a href="diseases.html">틱 장애</a><a href="diseases.html">불안</a><a href="diseases.html">우울</a><a href="diseases.html">자폐 스펙트럼</a><a href="diseases.html">학교 적응 어려움</a><a href="diseases.html">수면 문제</a><a href="diseases.html">분노 조절</a></div>
</section>

<!-- ③ 의료진 -->
<section class="blk" id="docs">
  <div class="blk-h"><div><span class="no">③ 의료진</span><h2>소아청소년정신과 의료진</h2></div><a class="more" href="doctor.html">전체 보기 →</a></div>
  <div class="grid3">
    {doc_card("이서하 교수", "병원장 · 소아청소년정신과", "불안 · 우울 · ADHD", ["월 오전", "수 오후"], img="B-01")}
    {doc_card("[의료진 이름] 교수", "소아청소년정신과", "[전문분야]", ["화 오전", "목 오후"], "#", img="B-04")}
    {doc_card("[의료진 이름] 교수", "소아청소년정신과", "[전문분야]", ["수 오전", "금 오전"], "#", img="B-05")}
  </div>
</section>

<!-- ④ 진료시간표 -->
<section class="blk" id="sched">
  <div class="blk-h"><div><span class="no">④ 진료시간표</span><h2>이번 주 진료시간표</h2><p>휴진은 공지로 알려 드려요.</p></div></div>
  <div class="sched-wrap"><table class="sched">
    <thead><tr><th>의료진</th><th></th><th>월</th><th>화</th><th>수</th><th>목</th><th>금</th><th>토</th></tr></thead>
    <tbody>
      <tr><td class="d" rowspan="2">이서하 교수</td><td>오전</td><td><i class="o"></i></td><td class="x">–</td><td class="x">–</td><td class="x">–</td><td class="x">–</td><td class="x">–</td></tr>
      <tr><td>오후</td><td class="x">–</td><td class="x">–</td><td><i class="o"></i></td><td class="x">–</td><td class="x">–</td><td class="x">–</td></tr>
      <tr><td class="d" rowspan="2">[의료진 이름]</td><td>오전</td><td class="x">–</td><td><i class="o"></i></td><td class="x">–</td><td class="x">–</td><td class="x">–</td><td class="x">–</td></tr>
      <tr><td>오후</td><td class="x">–</td><td class="x">–</td><td class="x">–</td><td><i class="o"></i></td><td class="x">–</td><td class="x">–</td></tr>
    </tbody>
  </table></div>
</section>

<!-- ⑤ 함께 보는 센터 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑤ 함께 보는 곳</span><h2>함께 진료하는 센터</h2></div></div>
  <div class="grid3">
    <a class="card" href="#"><b>마음건강센터</b><p style="font-size:14px;color:var(--sub);margin-top:6px">상담 · 놀이치료 · 보호자 교육</p></a>
    <a class="card" href="#"><b>발달센터</b><p style="font-size:14px;color:var(--sub);margin-top:6px">언어 · 운동 발달 평가</p></a>
    <a class="card" href="school.html"><b>병원학교</b><p style="font-size:14px;color:var(--sub);margin-top:6px">입원 중 학습과 학교 연계</p></a>
  </div>
</section>

<!-- ⑥ 진료 준비 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑥ 진료 준비</span><h2>처음 오기 전에 같이 봐요</h2></div></div>
  <div class="grid2">
    <a class="card" href="prepare.html"><b>심리검사 받는 날</b><p style="font-size:14px;color:var(--sub);margin-top:6px">보호자용 · 아이와 함께 읽기</p></a>
    <a class="card" href="prepare.html"><b>첫 상담 받는 날</b><p style="font-size:14px;color:var(--sub);margin-top:6px">무엇을 묻는지, 얼마나 걸리는지</p></a>
  </div>
</section>

<!-- ⑦ 소식 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑦ 연구 · 소식</span><h2>소아청소년정신과 소식</h2></div><a class="more" href="#">더 보기 →</a></div>
  <div class="grid3">
    <a class="card" href="#"><small style="color:var(--sub)">연구</small><p style="margin-top:6px;font-weight:700">[소식 제목 자리]</p></a>
    <a class="card" href="#"><small style="color:var(--sub)">보호자 교실</small><p style="margin-top:6px;font-weight:700">[소식 제목 자리]</p></a>
    <a class="card" href="#"><small style="color:var(--sub)">공지</small><p style="margin-top:6px;font-weight:700">[소식 제목 자리]</p></a>
  </div>
</section>

<!-- ⑧ 위치 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑧ 위치</span><h2>찾아오는 길</h2></div></div>
  <div class="grid2" style="align-items:center">
    <div class="ph" style="height:240px;border-radius:var(--r)"></div>
    <div><p style="font-size:18px;font-weight:700">[건물 · 층 미정]</p><p style="margin-top:6px;color:var(--sub)">접수 후 대기실에서 아이 이름으로 불러 드려요.</p></div>
  </div>
</section>
"""
page("dept.html", "소아청소년정신과", "진료과·센터", ["진료과·센터", "소아청소년정신과"], "Child &amp; Adolescent Psychiatry",
     "소아청소년정신과", "진료과 페이지 뼈대예요. 다른 분과도 같은 틀로 만들어요.", DEPT_LNB, "소아청소년정신과", dept_body)

# ---------------------------------------------------------------- 2. 의료진 프로필
DOC_LNB = [("의료진 찾기", "#"), ("진료과별 의료진", "#"), ("진료시간표", "#"), ("칭찬합니다", "#")]
def sched_rows(slots):
    days = ["월", "화", "수", "목", "금", "토"]
    rows = []
    for ap in ["오전", "오후"]:
        cells = "".join('<td><i class="o"></i></td>' if f"{d} {ap}" in slots else '<td class="x">–</td>' for d in days)
        rows.append(f'      <tr><td class="d">{ap}</td>{cells}</tr>')
    return "\n".join(rows)

def doc_body_for(name, role, dept_line, promise, age, slots, chips, career1):
    chip_html = "".join(f'<a href="diseases.html">{c}</a>' for c in chips)
    return f"""
<!-- ① 기본 정보 -->
<section class="blk">
  <div style="display:grid;grid-template-columns:340px 1fr;gap:48px;align-items:start" class="doc-top">
    <img class="doc-top-pic" src="images/photos/{DOC_IMG[name]}.webp" alt="{name} 교수" style="width:100%;height:420px;object-fit:cover;object-position:50% 0;border-radius:var(--r);background:var(--brand-soft)">
    <div>
      <span class="no">① 기본 정보</span>
      <p style="font-size:14px;color:var(--sub)">{dept_line}</p>
      <h2 style="font-size:36px;font-weight:800;letter-spacing:-.03em;margin-top:4px">{name} <span style="font-size:20px;font-weight:600;color:var(--sub)">{role}</span></h2>
      <p class="calm" style="margin-top:22px">아이와의 진료 약속 — "{promise}"</p>
      <div class="btns" style="margin-top:26px"><a class="btn pri" href="#">진료예약</a><a class="btn" href="#sched">진료시간 보기</a><a class="btn" href="#">칭찬하기</a></div>
      <div class="note" style="margin-top:22px"><b>대상 연령</b> · {age}</div>
    </div>
  </div>
</section>

<!-- ② 외래 시간표 -->
<section class="blk" id="sched">
  <div class="blk-h"><div><span class="no">② 외래 시간표</span><h2>진료 시간</h2></div></div>
  <div class="sched-wrap"><table class="sched">
    <thead><tr><th></th><th>월</th><th>화</th><th>수</th><th>목</th><th>금</th><th>토</th></tr></thead>
    <tbody>
{sched_rows(slots)}
    </tbody>
  </table></div>
</section>

<!-- ③ 전문분야 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 전문분야 · 진료 질환</span><h2>이런 진료를 해요</h2><p>누르면 질환 설명으로 이어져요.</p></div></div>
  <div class="chips">{chip_html}</div>
</section>

<!-- ④~⑥ 학력 · 경력 · 연구 -->
<section class="blk">
  <div class="grid3">
    <div><span class="no">④ 학력</span><h3 style="font-size:19px;font-weight:700;margin-bottom:12px">학력</h3><ul style="font-size:15px;color:var(--sub);display:grid;gap:6px"><li>[학력 미정]</li><li>[학력 미정]</li></ul></div>
    <div><span class="no">⑤ 경력</span><h3 style="font-size:19px;font-weight:700;margin-bottom:12px">경력</h3><ul style="font-size:15px;color:var(--sub);display:grid;gap:6px"><li>{career1}</li><li>[경력 미정]</li></ul></div>
    <div><span class="no">⑥ 연구 · 학회</span><h3 style="font-size:19px;font-weight:700;margin-bottom:12px">연구 · 학회</h3><ul style="font-size:15px;color:var(--sub);display:grid;gap:6px"><li>[논문 제목 자리]</li><li>[학회 활동 자리]</li></ul></div>
  </div>
</section>

<!-- ⑦ 방송 · 칼럼 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑦ 방송 · 칼럼</span><h2>{name} 교수의 글</h2></div></div>
  <div class="grid3">
    <a class="card" href="#"><small style="color:var(--sub)">보호자 칼럼</small><p style="margin-top:6px;font-weight:700">[칼럼 제목 자리]</p></a>
    <a class="card" href="#"><small style="color:var(--sub)">영상</small><p style="margin-top:6px;font-weight:700">[영상 제목 자리]</p></a>
    <a class="card" href="#"><small style="color:var(--sub)">인터뷰</small><p style="margin-top:6px;font-weight:700">[인터뷰 제목 자리]</p></a>
  </div>
</section>

<!-- ⑧ 칭찬 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑧ 칭찬합니다</span><h2>보호자가 남긴 이야기</h2></div><a class="more" href="#">칭찬 남기기 →</a></div>
  <div class="grid2">
    <div class="card"><p>[칭찬 글 자리]</p><small style="color:var(--faint)">보호자 · 날짜</small></div>
    <div class="card"><p>[칭찬 글 자리]</p><small style="color:var(--faint)">보호자 · 날짜</small></div>
  </div>
</section>
"""

DOC_IMG = {"이서하": "B-01", "윤서준": "B-02", "오세린": "B-03"}
doc_css = "<style>@media (max-width:900px){.doc-top{grid-template-columns:1fr!important}.doc-top .ph,.doc-top .doc-top-pic{height:340px!important}}</style>"
DOCTORS = [
    # 파일, 이름, 직함, 소속 줄, 진료 약속, 대상 연령, 외래, 진료 질환, 첫 경력
    ("doctor.html", "이서하", "교수 · 병원장", "소아청소년정신과 · 마음건강센터", "아이가 하고 싶은 말을 먼저 듣습니다",
     '영유아 · 학령기 · 청소년 <span class="tbd">확인 필요</span>', {"월 오전", "수 오후"},
     ["불안", "우울", "ADHD", "학교 적응 어려움", "몸이 아픈 아이의 마음 돌봄"], "새봄대학교병원 병원장"),
    ("doctor-yoon.html", "윤서준", "교수", "소아내과(소아심장) · 소아심장센터", "작은 심장 소리도 끝까지 듣습니다",
     '<span class="tbd">미정</span>', {"화 오전", "목 오전"},
     ["선천성 심장병", "심잡음", "부정맥"], "새봄대학교병원 소아심장센터"),
    ("doctor-oh.html", "오세린", "교수", "소아청소년과(소아신경) · 발달센터", "아이의 속도에 맞춰 함께 걷습니다",
     '<span class="tbd">미정</span>', {"월 오후", "금 오전"},
     ["발달 지연", "언어 지연", "열성경련", "두통"], "새봄대학교병원 발달센터"),
]
for fn, nm, role, dl, prom, age, slots, chips, c1 in DOCTORS:
    page(fn, f"{nm} 교수", "의료진", ["의료진", "의료진 찾기", f"{nm} 교수"], "Medical Specialist",
         f"{nm} 교수", "의료진 프로필 뼈대예요. 모든 교수 페이지가 같은 순서로 보여요.", DOC_LNB, "의료진 찾기",
         doc_body_for(nm, role, dl, prom, age, slots, chips, c1), extra_css=doc_css)

# ---------------------------------------------------------------- 3. 진료 준비 가이드
GUARD_LNB = [("처음 오셨나요", "first-visit.html"), ("진료 준비 가이드", "prepare.html"), ("입원 생활", "#"), ("편의시설", "#"),
             ("보호자 지원", "#"), ("자주 묻는 질문", "#")]
prep_body = """
<!-- ① 방문 유형 -->
<section class="blk">
  <span class="no">① 방문 유형</span>
  <h2 style="font-size:24px;font-weight:700;margin-bottom:18px">어떤 일로 오시나요?</h2>
  <div class="pick" id="pickType">
    <button aria-pressed="true" data-v="외래">외래 진료<small>진료실에서 만나요</small></button>
    <button aria-pressed="false" data-v="검사">검사<small>채혈 · MRI · 심리검사</small></button>
    <button aria-pressed="false" data-v="수술·시술">수술 · 시술<small>당일 · 입원 수술</small></button>
    <button aria-pressed="false" data-v="입원">입원<small>병실에서 지내요</small></button>
    <button aria-pressed="false" data-v="응급">응급<small>지금 아파요</small></button>
  </div>
</section>

<!-- ② 아이 나이 -->
<section class="blk">
  <span class="no">② 아이 나이</span>
  <h2 style="font-size:24px;font-weight:700;margin-bottom:18px">아이는 몇 살인가요?</h2>
  <div class="pick" id="pickAge">
    <button aria-pressed="false" data-v="0–2세">0–2세<small>신생아 · 영아</small></button>
    <button aria-pressed="true" data-v="3–5세">3–5세<small>유아</small></button>
    <button aria-pressed="false" data-v="6–12세">6–12세<small>어린이</small></button>
    <button aria-pressed="false" data-v="13–18세">13–18세<small>청소년</small></button>
  </div>
</section>

<!-- ③ 결과: 보호자용 / 아이와 함께 읽기 -->
<section class="blk" id="result">
  <span class="no">③ 준비 안내</span>
  <h2 style="font-size:26px;font-weight:700;letter-spacing:-.03em" id="resTitle">외래 진료 · 3–5세</h2>
  <div class="seg no-print" role="tablist" style="margin-top:20px">
    <button role="tab" aria-selected="true" data-tab="g">보호자용</button>
    <button role="tab" aria-selected="false" data-tab="k">아이와 함께 읽기</button>
    <button role="tab" aria-selected="false" data-tab="s">형제자매</button>
  </div>

  <div data-pane="g" style="margin-top:28px" class="grid2">
    <div>
      <h3 style="font-size:19px;font-weight:700">언제, 어떻게 이야기할까요</h3>
      <p style="margin-top:8px;color:var(--sub)" id="talkWhen">이 나이는 하루 전에 짧고 쉽게 이야기해 주세요.</p>
      <h3 style="font-size:19px;font-weight:700;margin-top:28px">준비물 체크리스트</h3>
      <div class="check" style="margin-top:12px">
        <label><input type="checkbox">건강보험 정보 · 이전 진료 기록</label>
        <label><input type="checkbox">먹고 있는 약 (이름 사진도 괜찮아요)</label>
        <label><input type="checkbox">아이가 좋아하는 장난감이나 책 하나</label>
        <label><input type="checkbox">간식 · 물 <span class="chip" id="fastTag">금식 시간 꼭 확인</span></label>
      </div>
    </div>
    <div>
      <h3 style="font-size:19px;font-weight:700">보호자도 챙겨요</h3>
      <p style="margin-top:8px;color:var(--sub)">보호자가 편안하면 아이도 덜 긴장해요. 궁금한 점은 미리 적어 오세요.</p>
      <div class="note" style="margin-top:18px"><b>금식 안내</b> · 검사·수술은 금식 시간이 따로 있어요. 예약 문자의 안내를 따라 주세요.</div>
      <div class="btns no-print" style="margin-top:22px"><a class="btn" href="#">놀이·준비 전문가에게 묻기</a><button class="btn" onclick="print()">체크리스트 인쇄</button></div>
    </div>
  </div>

  <div data-pane="k" hidden style="margin-top:28px">
    <div class="grid2" style="align-items:center">
      <div class="ph" style="height:320px;border-radius:var(--r)"></div>
      <div>
        <p class="calm">병원에 가는 건 벌이 아니에요.</p>
        <p style="margin-top:16px;font-size:18px;line-height:1.8" id="kidText">오늘은 의사 선생님을 만나요.<br>선생님은 몸이 어떤지 물어보고, 살펴봐요.</p>
        <div class="btns" style="margin-top:20px"><a class="btn" href="tour.html">사진으로 미리 보기</a><a class="btn" href="books.html">그림책 · 영상 보기</a></div>
      </div>
    </div>
  </div>

  <div data-pane="s" hidden style="margin-top:28px">
    <p style="font-size:17px">형제자매도 걱정하고 있어요. 아픈 아이가 왜 병원에 가는지, 언제 돌아오는지 짧게 알려 주세요.</p>
    <div class="ph" style="height:200px;border-radius:var(--r);margin-top:20px"></div>
  </div>
</section>
"""
prep_js = """<script>
(function(){
  var type='외래',age='3–5세';
  var talk={'0–2세':'말보다 안아 주기와 익숙한 물건이 도움이 돼요.','3–5세':'하루 전에 짧고 쉽게 이야기해 주세요.','6–12세':'2–3일 전에 무엇을 하는지 솔직하게 알려 주세요.','13–18세':'아이가 직접 묻고 정할 수 있게 해 주세요.'};
  var kid={'외래':'오늘은 의사 선생님을 만나요.<br>선생님은 몸이 어떤지 물어보고, 살펴봐요.','검사':'오늘은 몸 안을 사진 찍듯이 살펴봐요.<br>움직이지 않으면 금방 끝나요.','수술·시술':'자는 동안 선생님이 아픈 곳을 고쳐 줘요.<br>일어나면 엄마 아빠가 옆에 있어요.','입원':'며칠 동안 병원에서 자요.<br>좋아하는 물건을 가져가도 돼요.','응급':'지금 아픈 곳을 빨리 봐 줄 선생님이 있어요.<br>무서우면 손을 꼭 잡아요.'};
  function upd(){
    document.getElementById('resTitle').textContent=(type==='외래'?'외래 진료':type)+' · '+age;
    document.getElementById('talkWhen').textContent=talk[age];
    document.getElementById('kidText').innerHTML=kid[type];
    document.getElementById('fastTag').style.display=(type==='검사'||type==='수술·시술')?'inline-block':'none';
  }
  function bind(id,set){
    var bs=[].slice.call(document.querySelectorAll('#'+id+' button'));
    bs.forEach(function(b){b.onclick=function(){bs.forEach(function(x){x.setAttribute('aria-pressed',x===b)});set(b.dataset.v);upd()}});
  }
  bind('pickType',function(v){type=v});bind('pickAge',function(v){age=v});
  var tabs=[].slice.call(document.querySelectorAll('.seg button'));
  tabs.forEach(function(t){t.onclick=function(){tabs.forEach(function(x){x.setAttribute('aria-selected',x===t)});
    [].slice.call(document.querySelectorAll('[data-pane]')).forEach(function(p){p.hidden=p.dataset.pane!==t.dataset.tab})}});
  upd();
})();
</script>"""
page("prepare.html", "진료 준비 가이드", "보호자 안내", ["보호자 안내", "진료 준비 가이드"], "Prepare for Your Visit",
     "진료 준비 가이드", "방문 유형과 아이 나이를 고르면 맞는 안내가 나와요.", GUARD_LNB, "진료 준비 가이드", prep_body, script=prep_js)

# ---------------------------------------------------------------- 4. 처음 오셨나요
CARE_LNB = [("진료예약", "#"), ("처음 오셨나요", "first-visit.html"), ("진료시간표", "#"), ("소아응급실", "index.html#er"),
            ("입원 · 퇴원", "#"), ("진료비 · 서류", "#"), ("오시는 길", "#")]
first_body = """
<!-- ① 3단계 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">① 처음 오셨나요</span><h2>상담부터 방문까지 세 단계예요</h2></div></div>
  <div class="steps">
    <div class="step"><h3>상담</h3><p>상담 간호사가 아이 상태를 듣고 맞는 진료과를 알려 드려요.</p></div>
    <div class="step"><h3>예약</h3><p>온라인 · 전화로 예약해요. 대리 예약도 할 수 있어요.</p></div>
    <div class="step"><h3>방문</h3><p>진료 30분 전에 와서 접수해 주세요.</p></div>
  </div>
  <div class="btns" style="margin-top:24px"><a class="btn pri" href="#">첫방문 상담 신청</a><a class="btn" href="#">바로 예약하기</a><a class="btn" href="#">대표전화 [미정]</a></div>
</section>

<!-- ② 준비물 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 준비물</span><h2>가져오면 좋은 것</h2></div><a class="more" href="prepare.html">진료 준비 가이드 →</a></div>
  <div class="grid4">
    <div class="card"><b>건강보험 정보</b><p style="font-size:14px;color:var(--sub);margin-top:6px">보호자 신분증 포함</p></div>
    <div class="card"><b>이전 진료 기록</b><p style="font-size:14px;color:var(--sub);margin-top:6px">소견서 · 검사 결과</p></div>
    <div class="card"><b>영상 CD</b><p style="font-size:14px;color:var(--sub);margin-top:6px">다른 병원에서 찍은 경우</p></div>
    <div class="card"><b>먹는 약</b><p style="font-size:14px;color:var(--sub);margin-top:6px">약 봉투나 사진</p></div>
  </div>
</section>

<!-- ③ 동선 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 동선</span><h2>도착부터 귀가까지</h2></div></div>
  <div class="ph" style="height:200px;border-radius:var(--r)"></div>
</section>

<!-- ④ 편의시설 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">④ 편의시설</span><h2>아이와 함께 쓰는 곳</h2></div></div>
  <div class="grid4">
    <div class="card"><b>수유실</b><p style="font-size:14px;color:var(--sub);margin-top:6px">[층 미정]</p></div>
    <div class="card"><b>기저귀 교환실</b><p style="font-size:14px;color:var(--sub);margin-top:6px">[층 미정]</p></div>
    <div class="card"><b>유모차 대여</b><p style="font-size:14px;color:var(--sub);margin-top:6px">[위치 미정]</p></div>
    <div class="card"><b>놀이 공간</b><p style="font-size:14px;color:var(--sub);margin-top:6px">[층 미정]</p></div>
  </div>
</section>

<!-- ⑤ 대리 예약 · 발급 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑤ 대리 예약 · 발급</span><h2>보호자가 대신할 수 있어요</h2></div></div>
  <div class="grid2">
    <div class="card"><b>대리 예약</b><p style="font-size:14px;color:var(--sub);margin-top:6px">보호자 이름으로 아이 진료를 예약해요.</p></div>
    <div class="card"><b>14세 미만 대리 인증 · 서류 발급</b><p style="font-size:14px;color:var(--sub);margin-top:6px">필요한 서류는 [미정]</p></div>
  </div>
</section>

<!-- ⑥ 보호자 지원 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑥ 보호자 지원</span><h2>보호자를 돕는 사람들</h2></div></div>
  <div class="grid3">
    <div class="card"><b>의료사회복지</b><p style="font-size:14px;color:var(--sub);margin-top:6px">치료 중 생기는 어려움 상담</p></div>
    <div class="card"><b>진료비 상담</b><p style="font-size:14px;color:var(--sub);margin-top:6px">지원 제도 안내</p></div>
    <div class="card"><b>형제자매 돌봄</b><p style="font-size:14px;color:var(--sub);margin-top:6px">함께 온 아이를 위한 공간</p></div>
  </div>
</section>

<!-- ⑦ 자주 묻는 질문 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑦ 자주 묻는 질문</span><h2>자주 묻는 질문</h2></div></div>
  <div class="acc">
    <details><summary>어느 진료과로 가야 할지 모르겠어요.</summary><p>첫방문 상담을 신청하면 상담 간호사가 알맞은 진료과를 안내해 드려요.</p></details>
    <details><summary>다른 병원 소견서가 꼭 있어야 하나요?</summary><p>[답변 미정]</p></details>
    <details><summary>아이 혼자 진료를 받을 수 있나요?</summary><p>[답변 미정] 청소년은 본인 상담 시간을 따로 둘 수 있어요.</p></details>
    <details><summary>주차할 수 있나요?</summary><p>[답변 미정]</p></details>
  </div>
</section>

<!-- ⑧ 상담 연결 -->
<section class="blk">
  <div class="note" style="display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;padding:28px">
    <div><b style="font-size:18px">아직 궁금한 게 있나요?</b><p style="margin-top:4px">상담 간호사가 전화로 도와드려요.</p></div>
    <div class="btns"><a class="btn pri" href="#">첫방문 상담 신청</a><a class="btn er" href="index.html#er">소아응급 24시</a></div>
  </div>
</section>
"""
page("first-visit.html", "처음 오셨나요", "진료 안내", ["진료 안내", "처음 오셨나요"], "First Visit",
     "처음 오셨나요", "처음 오는 보호자를 위한 안내예요.", CARE_LNB, "처음 오셨나요", first_body)

# ================================================================ 아이와 함께 (4쪽)
KIDS_LNB = [("병원 미리 보기", "tour.html"), ("그림책 · 영상", "books.html"), ("10대 공간", "teens.html"), ("병원학교", "school.html")]

# 탭(보호자용 / 아이와 함께 읽기)과 고르기 버튼 공통 스크립트
TAB_JS = """<script>
(function(){
  [].slice.call(document.querySelectorAll('.seg')).forEach(function(seg){
    var box=seg.closest('section'),tabs=[].slice.call(seg.querySelectorAll('button'));
    tabs.forEach(function(t){t.onclick=function(){tabs.forEach(function(x){x.setAttribute('aria-selected',x===t)});
      [].slice.call(box.querySelectorAll('[data-pane]')).forEach(function(p){p.hidden=p.dataset.pane!==t.dataset.tab})}});
  });
})();
</script>"""

# ---------------------------------------------------------------- 5. 병원 미리 보기
def stop(no, name, kid, routes, ph):
    return f"""<article class="stop" data-r="{routes}"><div class="ph"></div><div class="b"><small>{no}</small><h3>{name}</h3><p>{kid}</p></div></article>"""

tour_body = f"""
<!-- ① 어디에 가나요 -->
<section class="blk">
  <span class="no">① 오늘 가는 곳</span>
  <h2 style="font-size:24px;font-weight:700;margin-bottom:6px">오늘은 병원 어디에 가요?</h2>
  <p style="color:var(--sub);margin-bottom:18px">고르면 그날 들르는 곳만 순서대로 남아요.</p>
  <div class="pick" id="pickRoute">
    <button aria-pressed="true" data-v="all">전부 보기<small>병원 한 바퀴</small></button>
    <button aria-pressed="false" data-v="o">진료 보러<small>외래</small></button>
    <button aria-pressed="false" data-v="t">검사 받으러<small>채혈 · 사진 찍기</small></button>
    <button aria-pressed="false" data-v="s">수술 받으러<small>당일 · 입원 수술</small></button>
    <button aria-pressed="false" data-v="h">자고 가요<small>입원</small></button>
    <button aria-pressed="false" data-v="e">많이 아파요<small>응급실</small></button>
  </div>
</section>

<!-- ② 장소 따라가기 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 장소 따라가기</span><h2>사진으로 한 곳씩 가 봐요</h2><p>사진마다 아이에게 읽어 주는 짧은 문장이 붙어 있어요.</p></div></div>
  <div class="stops" id="stops">
    {stop("01", "병원 입구", "커다란 문을 지나면 병원이에요. 엄마 아빠 손을 잡고 들어가요.", "o t s h", "병원 입구 사진")}
    {stop("02", "접수하는 곳", "어른들이 내 이름을 알려 줘요. 이름표를 받을 수도 있어요.", "o t s h", "접수대 사진")}
    {stop("03", "기다리는 곳", "내 이름이 불릴 때까지 책을 보거나 놀아요.", "o t", "대기실 · 놀이 코너 사진")}
    {stop("04", "진료실", "선생님이 어디가 아픈지 물어보고, 청진기로 소리를 들어요.", "o", "진료실 사진")}
    {stop("05", "채혈실", "팔에서 피를 조금 뽑아요. 따끔하고 금방 끝나요.", "t", "채혈실 사진")}
    {stop("06", "사진 찍는 방", "커다란 기계가 몸속 사진을 찍어요. 가만히 있으면 돼요.", "t", "MRI · 엑스레이실 사진")}
    {stop("07", "수술 전 기다리는 방", "옷을 갈아입고, 좋아하는 인형과 함께 기다려요.", "s", "수술 대기실 사진")}
    {stop("08", "수술실", "자는 동안 선생님들이 아픈 곳을 고쳐 줘요.", "s", "수술실 사진 (아이 눈높이)")}
    {stop("09", "깨어나는 방", "눈을 뜨면 간호사 선생님이 옆에 있어요.", "s", "회복실 사진")}
    {stop("10", "병실", "며칠 동안 지내는 내 방이에요. 침대 옆에 보호자가 있어요.", "s h", "병실 사진")}
    {stop("11", "놀이방 · 병원학교", "놀고, 그림 그리고, 공부도 할 수 있어요.", "h", "놀이방 · 병원학교 사진")}
    {stop("12", "소아응급실", "아픈 곳을 빨리 봐 주는 곳이에요. 밤에도 선생님이 있어요.", "e", "소아응급실 사진")}
  </div>
</section>

<!-- ③ 가상 투어 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 가상 투어</span><h2>360도로 둘러보기</h2><p>화면을 돌리면 방 안을 둘러볼 수 있어요.</p></div></div>
  <div class="ph" style="height:420px;border-radius:var(--r)"></div>
</section>

<!-- ④ 같이 읽기 / 보호자용 -->
<section class="blk">
  <span class="no">④ 보기 전에</span>
  <div class="seg" role="tablist" style="margin-top:6px">
    <button role="tab" aria-selected="true" data-tab="k">아이와 함께 읽기</button>
    <button role="tab" aria-selected="false" data-tab="g">보호자용</button>
  </div>
  <div data-pane="k" style="margin-top:28px" class="grid2">
    <div class="ph" style="height:260px;border-radius:var(--r)"></div>
    <div>
      <p class="calm">병원은 아픈 곳을 낫게 해 주는 곳이에요.</p>
      <p style="margin-top:16px;font-size:18px;line-height:1.8">병원에는 아이들만 오는 층이 따로 있어요.<br>사진을 보면서 어디가 제일 궁금한지 골라 봐요.<br>궁금한 건 선생님에게 물어봐도 돼요.</p>
    </div>
  </div>
  <div data-pane="g" hidden style="margin-top:28px" class="grid2">
    <div>
      <h3 style="font-size:19px;font-weight:700">언제 같이 보면 좋을까요</h3>
      <p style="margin-top:8px;color:var(--sub)">방문 하루이틀 전에 같이 보면 좋아요. 아이가 무서워하는 장소는 건너뛰어도 괜찮아요.</p>
      <h3 style="font-size:19px;font-weight:700;margin-top:28px">함께 보면 좋은 페이지</h3>
      <div class="btns" style="margin-top:12px"><a class="btn" href="prepare.html">진료 준비 가이드</a><a class="btn" href="books.html">그림책 · 영상</a></div>
    </div>
    <div class="note"><b>직접 둘러보기</b> · 입원이나 수술 전에 병원을 미리 와서 보는 방문 프로그램 · 매주 토요일 오전, 진료 준비 상담실에 전화로 신청해요</div>
  </div>
</section>
"""
tour_js = """<script>
(function(){
  var bs=[].slice.call(document.querySelectorAll('#pickRoute button')),st=[].slice.call(document.querySelectorAll('#stops .stop'));
  bs.forEach(function(b){b.onclick=function(){
    bs.forEach(function(x){x.setAttribute('aria-pressed',x===b)});
    var v=b.dataset.v;
    st.forEach(function(s){s.hidden=!(v==='all'||s.dataset.r.split(' ').indexOf(v)>-1)});
  }});
  var h=location.hash.slice(1),hb=bs.filter(function(b){return b.dataset.v===h})[0]; if(hb) hb.click();
})();
</script>""" + TAB_JS
page("tour.html", "병원 미리 보기", "아이와 함께", ["아이와 함께", "병원 미리 보기"], "Hospital Preview",
     "병원 미리 보기", "아이와 함께 사진과 가상 투어로 병원을 먼저 둘러봐요.", KIDS_LNB, "병원 미리 보기", tour_body, script=tour_js)

# ---------------------------------------------------------------- 6. 그림책 · 영상
def book(topic, age, title, fmt, mins):
    f = "".join(f"<span>{x}</span>" for x in fmt)
    return f"""<article class="book" data-t="{topic}"><div class="ph"></div><div class="b"><small>{age}</small><h3>{title} <span class="tbd">가제</span></h3><div class="days">{f}<span>{mins}</span></div><div class="btns"><a class="pri" href="#">같이 보기</a><a href="#">보호자 안내</a></div></div></article>"""

books_body = f"""
<!-- ① 이번 주 함께 읽어요 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div class="ph" style="height:320px;border-radius:var(--r)"></div>
    <div>
      <span class="no">① 이번 주 함께 읽어요</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">[대표 그림책 제목 자리]</h2>
      <p style="margin-top:12px;color:var(--sub)">처음 병원에 오는 아이가 하루를 따라가는 이야기예요.</p>
      <div class="btns" style="margin-top:22px"><a class="btn pri" href="#">같이 읽기</a><a class="btn" href="#">소리로 듣기</a><a class="btn" href="#">인쇄해서 읽기</a></div>
    </div>
  </div>
</section>

<!-- ② 고르기 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 골라 보기</span><h2>무엇이 걱정되나요?</h2><p>주제를 고르면 그 이야기만 보여요.</p></div></div>
  <div class="chips filt" id="pickTopic">
    <button aria-pressed="true" data-v="all">전체</button>
    <button aria-pressed="false" data-v="needle">주사 · 채혈</button>
    <button aria-pressed="false" data-v="scan">사진 찍기 (MRI · CT)</button>
    <button aria-pressed="false" data-v="surgery">수술</button>
    <button aria-pressed="false" data-v="stay">입원 첫날</button>
    <button aria-pressed="false" data-v="er">응급실</button>
    <button aria-pressed="false" data-v="mind">마음 · 기분</button>
  </div>
  <div class="grid4" id="books" style="margin-top:24px">
    {book("needle", "3–5세 · 6–12세", "따끔, 하고 끝!", ["그림책", "영상"], "5분")}
    {book("needle", "6–12세", "내 피는 어디로 가요?", ["그림책"], "7분")}
    {book("scan", "3–5세 · 6–12세", "커다란 동그라미 기계", ["그림책", "영상"], "6분")}
    {book("surgery", "3–5세", "자고 일어나면", ["그림책", "소리"], "6분")}
    {book("surgery", "6–12세", "수술실에는 누가 있을까", ["영상"], "4분")}
    {book("stay", "3–5세 · 6–12세", "병원에서 자는 밤", ["그림책"], "8분")}
    {book("er", "3–5세 · 6–12세", "밤에 아플 때", ["그림책", "영상"], "5분")}
    {book("mind", "6–12세", "말하기 어려운 기분", ["그림책", "소리"], "7분")}
  </div>
  <p style="margin-top:16px;font-size:13px;color:var(--faint)">제목은 모두 자리표시예요. 실제 목록과 형식은 <span class="tbd">미정</span></p>
</section>

<!-- ③ 같이 읽기 / 보호자용 -->
<section class="blk">
  <span class="no">③ 읽기 전에</span>
  <div class="seg" role="tablist" style="margin-top:6px">
    <button role="tab" aria-selected="true" data-tab="g">보호자용</button>
    <button role="tab" aria-selected="false" data-tab="k">아이와 함께 읽기</button>
  </div>
  <div data-pane="g" style="margin-top:28px" class="grid3">
    <div class="card"><b>한 번에 한 권</b><p style="font-size:14px;color:var(--sub);margin-top:6px">오늘 받을 일과 같은 주제 하나만 골라 주세요.</p></div>
    <div class="card"><b>솔직하게</b><p style="font-size:14px;color:var(--sub);margin-top:6px">"하나도 안 아파"보다 "따끔하고 금방 끝나"가 더 도움이 돼요.</p></div>
    <div class="card"><b>다 읽고 나서</b><p style="font-size:14px;color:var(--sub);margin-top:6px">무엇이 제일 궁금했는지 물어봐 주세요.</p></div>
  </div>
  <div data-pane="k" hidden style="margin-top:28px">
    <p class="calm">무서운 마음이 드는 건 이상한 게 아니에요.</p>
    <p style="margin-top:16px;font-size:18px;line-height:1.8">[아이에게 읽어 주는 쉬운 문장 자리]<br>궁금한 이야기를 하나 골라 봐요.<br>다 보고 나면 엄마 아빠한테 하나만 물어봐요.</p>
  </div>
</section>

<!-- ④ 놀이 자료 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">④ 놀이 자료</span><h2>집에서 해 보는 병원 놀이</h2></div></div>
  <div class="grid3">
    <div class="card"><div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"></div><b>색칠 놀이</b><p style="font-size:14px;color:var(--sub);margin-top:6px">인쇄해서 색칠해요.</p></div>
    <div class="card"><div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"></div><b>용기 스티커판</b><p style="font-size:14px;color:var(--sub);margin-top:6px">하나 해낼 때마다 붙여요.</p></div>
    <div class="card"><div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"></div><b>종이 인형</b><p style="font-size:14px;color:var(--sub);margin-top:6px">의사, 간호사, 나</p></div>
  </div>
</section>
"""
books_js = """<script>
(function(){
  var bs=[].slice.call(document.querySelectorAll('#pickTopic button')),bk=[].slice.call(document.querySelectorAll('#books .book'));
  bs.forEach(function(b){b.onclick=function(){
    bs.forEach(function(x){x.setAttribute('aria-pressed',x===b)});
    bk.forEach(function(k){k.hidden=!(b.dataset.v==='all'||k.dataset.t===b.dataset.v)});
  }});
  var h=location.hash.slice(1),hb=bs.filter(function(b){return b.dataset.v===h})[0]; if(hb) hb.click();
})();
</script>""" + TAB_JS
page("books.html", "그림책 · 영상", "아이와 함께", ["아이와 함께", "그림책 · 영상"], "Stories &amp; Videos",
     "그림책 · 영상", "주사, 사진 찍기, 수술, 입원 첫날을 아이 눈높이 이야기로 미리 만나요.", KIDS_LNB, "그림책 · 영상", books_body, script=books_js)

# ---------------------------------------------------------------- 7. 10대 공간
teens_body = """
<!-- ① 인사 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div>
      <span class="no">① 10대 공간</span>
      <h2 style="font-size:30px;font-weight:700;letter-spacing:-.03em">내 몸, 내 진료.<br>내가 먼저 알아도 돼요.</h2>
      <p style="margin-top:12px;color:var(--sub)">보호자가 아니라 13–18세 본인에게 말하는 페이지예요. 궁금한 걸 직접 묻고, 직접 정하는 데 도움이 되는 것만 모았어요.</p>
    </div>
    <div class="ph" style="height:300px;border-radius:var(--r)"></div>
  </div>
</section>

<!-- ② 내 진료, 내가 묻기 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 내가 묻기</span><h2>진료실에서 물어볼 것</h2><p>체크해서 화면을 보여 주거나 메모로 저장해요.</p></div></div>
  <div class="grid2">
    <div class="check">
      <label><input type="checkbox">지금 내 몸에 무슨 일이 있는 거예요?</label>
      <label><input type="checkbox">검사나 치료는 아파요? 얼마나 걸려요?</label>
      <label><input type="checkbox">학교, 운동, 시험은 계속할 수 있어요?</label>
      <label><input type="checkbox">약을 먹으면 어떤 점이 달라져요?</label>
      <label><input type="checkbox">언제 다시 와야 해요?</label>
    </div>
    <div class="note"><b>나만의 질문</b> · 직접 적어 두는 메모 칸 자리 <span class="tbd">저장 방식 미정</span></div>
  </div>
</section>

<!-- ③ 혼자 이야기하는 시간 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 혼자 이야기하기</span><h2>보호자 없이 이야기하는 시간</h2></div></div>
  <div class="grid3">
    <div class="card"><b>따로 이야기할 수 있어요</b><p style="font-size:14px;color:var(--sub);margin-top:6px">원하면 진료 중 몇 분은 선생님과 둘이 이야기해요.</p></div>
    <div class="card"><b>비밀은 어디까지 지켜지나요</b><p style="font-size:14px;color:var(--sub);margin-top:6px">비밀 보장 범위와 예외 안내 <span class="tbd">미정</span></p></div>
    <div class="card"><b>말하기 어려우면</b><p style="font-size:14px;color:var(--sub);margin-top:6px">하고 싶은 말을 미리 적어서 보여 줘도 돼요.</p></div>
  </div>
</section>

<!-- ④ 입원 중 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">④ 입원 중</span><h2>입원해도 내 시간은 있어요</h2></div></div>
  <div class="grid4">
    <div class="card"><div class="ph" style="height:120px;border-radius:12px;margin-bottom:14px"></div><b>10대 라운지</b><p style="font-size:14px;color:var(--sub);margin-top:6px">[층 · 운영 시간 미정]</p></div>
    <div class="card"><div class="ph" style="height:120px;border-radius:12px;margin-bottom:14px"></div><b>공부 · 시험 준비</b><p style="font-size:14px;color:var(--sub);margin-top:6px"><a href="school.html" style="text-decoration:underline">병원학교</a>와 이어져요.</p></div>
    <div class="card"><div class="ph" style="height:120px;border-radius:12px;margin-bottom:14px"></div><b>친구 연락 · 면회</b><p style="font-size:14px;color:var(--sub);margin-top:6px">면회 규칙 [미정]</p></div>
    <div class="card"><div class="ph" style="height:120px;border-radius:12px;margin-bottom:14px"></div><b>또래 프로그램</b><p style="font-size:14px;color:var(--sub);margin-top:6px">[프로그램 이름 미정]</p></div>
  </div>
</section>

<!-- ⑤ 마음이 힘들 때 -->
<section class="blk">
  <div class="note" style="display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;padding:28px">
    <div><span class="no">⑤ 마음이 힘들 때</span><b style="font-size:18px;display:block">요즘 마음이 많이 무거운가요?</b><p style="margin-top:4px">마음건강센터에서 이야기를 들어요. 지금 많이 힘들다면 바로 연락할 곳 <span class="tbd">번호 미정</span></p></div>
    <div class="btns"><a class="btn pri" href="dept.html">마음건강센터</a><a class="btn er" href="index.html#er">소아응급 24시</a></div>
  </div>
</section>

<!-- ⑥ 성인 진료로 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑥ 어른 진료로 넘어가기</span><h2>언젠가는 내가 혼자 다녀요</h2><p>소아 진료를 마치고 성인 진료로 옮겨 가는 준비예요. 옮기는 나이 <span class="tbd">미정</span></p></div></div>
  <div class="steps">
    <div class="step"><h3>내 병 알기</h3><p>내 병 이름, 먹는 약, 알레르기를 직접 말할 수 있어요.</p></div>
    <div class="step"><h3>혼자 예약하기</h3><p>예약과 약 받기를 직접 해 봐요.</p></div>
    <div class="step"><h3>새 병원 만나기</h3><p>옮겨 갈 진료과와 미리 인사해요. 연계 병원 [미정]</p></div>
  </div>
</section>

<!-- ⑦ 먼저 다녀간 10대 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑦ 먼저 다녀간 사람</span><h2>먼저 입원했던 10대의 이야기</h2></div></div>
  <div class="grid3">
    <div class="card"><p>[이야기 글 자리]</p><small style="color:var(--faint)">나이 · 진료과</small></div>
    <div class="card"><p>[이야기 글 자리]</p><small style="color:var(--faint)">나이 · 진료과</small></div>
    <div class="card"><p>[이야기 글 자리]</p><small style="color:var(--faint)">나이 · 진료과</small></div>
  </div>
</section>
"""
page("teens.html", "10대 공간", "아이와 함께", ["아이와 함께", "10대 공간"], "Teen Space",
     "10대 공간", "청소년 본인이 직접 읽는 페이지예요.", KIDS_LNB, "10대 공간", teens_body)

# ---------------------------------------------------------------- 8. 병원학교
school_body = """
<!-- ① 소개 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div>
      <span class="no">① 병원학교</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">입원해도 학교는 이어집니다</h2>
      <p style="margin-top:12px;color:var(--sub)">오래 치료받는 아이가 배움과 친구를 놓치지 않도록 병원 안에서 수업을 해요.</p>
      <div class="btns" style="margin-top:24px"><a class="btn pri" href="#apply">입학 신청</a><a class="btn" href="#day">하루 시간표</a><a class="btn" href="#">전화 상담 [미정]</a></div>
    </div>
    <div class="ph" style="height:300px;border-radius:var(--r)"></div>
  </div>
</section>

<!-- ② 보호자용 / 아이와 함께 읽기 -->
<section class="blk">
  <span class="no">② 다닐 수 있는 아이</span>
  <div class="seg" role="tablist" style="margin-top:6px">
    <button role="tab" aria-selected="true" data-tab="g">보호자용</button>
    <button role="tab" aria-selected="false" data-tab="k">아이와 함께 읽기</button>
  </div>
  <div data-pane="g" style="margin-top:28px" class="grid3">
    <div class="card"><b>대상</b><p style="font-size:14px;color:var(--sub);margin-top:6px">유치원 · 초 · 중 · 고 학생 중 입원하거나 오래 통원하는 아이 <span class="tbd">기간 기준 미정</span></p></div>
    <div class="card"><b>출석 인정</b><p style="font-size:14px;color:var(--sub);margin-top:6px">다니던 학교 출석으로 이어지는지 <span class="tbd">미정</span></p></div>
    <div class="card"><b>비용</b><p style="font-size:14px;color:var(--sub);margin-top:6px">[미정]</p></div>
  </div>
  <div data-pane="k" hidden style="margin-top:28px" class="grid2">
    <div class="ph" style="height:240px;border-radius:var(--r)"></div>
    <div>
      <p class="calm">병원에도 학교가 있어요.</p>
      <p style="margin-top:16px;font-size:18px;line-height:1.8">[아이에게 읽어 주는 쉬운 문장 자리]<br>선생님이랑 공부하고, 만들기도 하고, 친구도 만나요.<br>몸이 힘든 날은 쉬어도 괜찮아요.</p>
    </div>
  </div>
</section>

<!-- ③ 수업 방식 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 수업 방식</span><h2>몸 상태에 맞춰 골라요</h2></div></div>
  <div class="grid3">
    <div class="card"><div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"></div><b>교실 수업</b><p style="font-size:14px;color:var(--sub);margin-top:6px">걸어서 올 수 있는 날, 병원학교 교실에서</p></div>
    <div class="card"><div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"></div><b>병실 찾아가는 수업</b><p style="font-size:14px;color:var(--sub);margin-top:6px">침대를 벗어나기 어려운 날</p></div>
    <div class="card"><div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"></div><b>원격 수업</b><p style="font-size:14px;color:var(--sub);margin-top:6px">감염 관리가 필요하거나 집에서 통원할 때</p></div>
  </div>
</section>

<!-- ④ 하루 시간표 -->
<section class="blk" id="day">
  <div class="blk-h"><div><span class="no">④ 하루 시간표</span><h2>병원학교의 하루 (예시)</h2><p>치료 일정이 먼저예요. 시간표는 <span class="tbd">미정</span></p></div></div>
  <div class="sched-wrap"><table class="sched">
    <thead><tr><th>시간</th><th>월</th><th>화</th><th>수</th><th>목</th><th>금</th></tr></thead>
    <tbody>
      <tr><td class="d">[시간]</td><td>국어</td><td>수학</td><td>국어</td><td>수학</td><td>독서</td></tr>
      <tr><td class="d">[시간]</td><td>수학</td><td>영어</td><td>과학</td><td>영어</td><td>미술</td></tr>
      <tr><td class="d">[시간]</td><td>음악</td><td>만들기</td><td>놀이</td><td>음악</td><td>생일 모임</td></tr>
    </tbody>
  </table></div>
</section>

<!-- ⑤ 학교로 돌아가기 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑤ 학교로 돌아가기</span><h2>퇴원하고 원래 학교로</h2></div></div>
  <div class="grid3">
    <div class="card"><b>담임 선생님과 연락</b><p style="font-size:14px;color:var(--sub);margin-top:6px">진도와 과제를 함께 맞춰요.</p></div>
    <div class="card"><b>반 친구들에게 설명</b><p style="font-size:14px;color:var(--sub);margin-top:6px">아이가 원하면 친구들에게 보낼 안내문을 같이 만들어요.</p></div>
    <div class="card"><b>학교생활 주의사항</b><p style="font-size:14px;color:var(--sub);margin-top:6px">체육, 급식, 감염 관리 안내문을 학교에 보내요.</p></div>
  </div>
</section>

<!-- ⑥ 신청 -->
<section class="blk" id="apply">
  <div class="blk-h"><div><span class="no">⑥ 신청 방법</span><h2>입학 신청은 세 단계예요</h2></div></div>
  <div class="steps">
    <div class="step"><h3>신청</h3><p>담당 간호사나 병원학교에 이야기해요. 신청서 [미정]</p></div>
    <div class="step"><h3>학교 연락</h3><p>다니던 학교와 출석 · 진도를 맞춰요.</p></div>
    <div class="step"><h3>첫 수업</h3><p>몸 상태를 보고 수업 방식을 정해요.</p></div>
  </div>
</section>

<!-- ⑦ 자주 묻는 질문 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑦ 자주 묻는 질문</span><h2>자주 묻는 질문</h2></div></div>
  <div class="acc">
    <details><summary>며칠만 입원해도 다닐 수 있나요?</summary><p>[답변 미정]</p></details>
    <details><summary>통원 치료 중에도 다닐 수 있나요?</summary><p>[답변 미정]</p></details>
    <details><summary>시험은 어떻게 하나요?</summary><p>[답변 미정]</p></details>
    <details><summary>형제자매도 같이 올 수 있나요?</summary><p>[답변 미정]</p></details>
  </div>
</section>
"""
page("school.html", "병원학교", "아이와 함께", ["아이와 함께", "병원학교"], "Hospital School",
     "병원학교", "입원하거나 오래 치료받는 아이를 위한 병원 안 학교예요.", KIDS_LNB, "병원학교", school_body, script=TAB_JS)

# ================================================================ 건강정보
HEALTH_LNB = [("질환백과", "diseases.html"), ("성장 · 발달", "growth.html"), ("예방접종", "vaccines.html"),
              ("응급 상황 대처", "emergency.html"), ("마음건강 자료", "mind.html"), ("건강 영상", "videos.html"),
              ("보호자 칼럼", "column.html")]

# 고르기 버튼 공통 스크립트: [data-filter="목록 id"][data-key="속성"] 안의 버튼(data-v)으로
# 목록 안 [data-item]을 걸러요. 여러 고르기를 함께 쓰면 모두 맞는 것만 남아요.
# 주소 끝 #이름 이 버튼의 data-hash와 같으면 그 버튼을 먼저 눌러 둬요.
FILTER_JS = """<script>
(function(){
  function apply(id){
    var gs=[].slice.call(document.querySelectorAll('[data-filter="'+id+'"]'));
    var list=document.getElementById(id); if(!list) return;
    var shown=0;
    [].slice.call(list.querySelectorAll('[data-item]')).forEach(function(it){
      var ok=gs.every(function(g){var on=g.querySelector('[aria-pressed="true"]');var v=on?on.dataset.v:'all';
        return v==='all'||(it.dataset[g.dataset.key]||'').split(' ').indexOf(v)>-1;});
      it.hidden=!ok; if(ok) shown++;
    });
    var em=document.querySelector('[data-empty="'+id+'"]'); if(em) em.hidden=shown>0;
  }
  [].slice.call(document.querySelectorAll('[data-filter]')).forEach(function(g){
    var bs=[].slice.call(g.querySelectorAll('button'));
    bs.forEach(function(b){b.onclick=function(){bs.forEach(function(x){x.setAttribute('aria-pressed',x===b)});apply(g.dataset.filter)}});
  });
  var h=location.hash.slice(1);
  if(h){var t=document.querySelector('[data-hash="'+h+'"]'); if(t) t.click();}
})();
</script>"""

def card(title, desc, href="#", small=None, ph=None):
    s = f'<small style="color:var(--sub)">{small}</small>' if small else ""
    p = f'<div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"></div>' if ph else ""
    tag = "a" if href else "div"
    hr = f' href="{href}"' if href else ""
    return f'<{tag} class="card"{hr}>{p}{s}<b style="display:block;margin-top:{4 if s else 0}px">{title}</b><p style="font-size:14px;color:var(--sub);margin-top:6px">{desc}</p></{tag}>'

def fbtns(list_id, key, opts, cls="chips filt"):
    out = []
    for i, o in enumerate(opts):
        v, label = o[0], o[1]
        hh = f' data-hash="{o[2]}"' if len(o) > 2 else ""
        out.append(f'<button aria-pressed="{"true" if i == 0 else "false"}" data-v="{v}"{hh}>{label}</button>')
    return f'<div class="{cls}" data-filter="{list_id}" data-key="{key}">{"".join(out)}</div>'

# ---------------------------------------------------------------- 9. 질환백과
CHO = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"
CHO_MAP = {"ㄲ": "ㄱ", "ㄸ": "ㄷ", "ㅃ": "ㅂ", "ㅆ": "ㅅ", "ㅉ": "ㅈ"}
def chosung(name):
    c = name[0]
    if "가" <= c <= "힣":
        k = CHO[(ord(c) - 0xAC00) // 588]
        return CHO_MAP.get(k, k)
    return "en"

CATS = [("growth", "성장 · 내분비"), ("resp", "호흡기 · 알레르기"), ("neuro", "신경 · 발달"), ("mind", "마음건강"),
        ("gi", "소화기 · 영양"), ("heart", "심장"), ("neo", "신생아"), ("surg", "소아외과")]
CAT_NAME = dict(CATS)
DISEASES = [("저신장", "growth"), ("성조숙증", "growth"), ("소아 비만", "growth"), ("천식", "resp"), ("아토피", "resp"),
            ("비염", "resp"), ("열성경련", "neuro"), ("언어 지연", "neuro"), ("두통", "neuro"), ("ADHD", "mind"),
            ("틱", "mind"), ("불안", "mind"), ("복통", "gi"), ("변비", "gi"), ("장염", "gi"), ("심잡음", "heart"),
            ("선천성 심장병", "heart"), ("미숙아", "neo"), ("황달", "neo"), ("탈장", "surg"), ("충수염", "surg")]

def dz_row(name, cat):
    dept = "dept.html" if cat == "mind" else "#"
    dname = "소아청소년정신과" if cat == "mind" else "[보는 분과]"
    return (f'<article class="dz" data-item data-c="{chosung(name)}" data-t="{cat}">'
            f'<div><small>{CAT_NAME[cat]}</small><h3>{name}</h3></div>'
            f'<p>보는 곳 · {dname}</p>'
            f'<div class="dz-l"><a class="pri" href="#ex">질환 보기</a><a href="{dept}">진료과</a><a href="doctor.html">의료진</a><a href="#">예약</a></div></article>')

cho_opts = [("all", "전체")] + [(c, c) for c in "ㄱㄴㄷㄹㅁㅂㅅㅇㅈㅊㅋㅌㅍㅎ"] + [("en", "A–Z")]
cat_opts = [("all", "모든 분야")] + list(CATS)
dz_list = "".join(dz_row(n, c) for n, c in sorted(DISEASES, key=lambda x: (chosung(x[0]) == "en", x[0])))

dz_body = f"""
<!-- ① 찾기 -->
<section class="blk">
  <span class="no">① 찾기</span>
  <h2 style="font-size:24px;font-weight:700;margin-bottom:16px">어떤 질환이 궁금하세요?</h2>
  <form class="sch" onsubmit="return false"><input type="search" placeholder="질환 이름, 증상으로 찾기 (예: 열, 기침, 키)" aria-label="질환 검색어"><button class="btn pri">찾기</button></form>
  <p style="margin-top:10px;font-size:13px;color:var(--faint)">검색은 아직 화면만 있어요. 증상 말로 찾는 방식 <span class="tbd">미정</span></p>
</section>

<!-- ② 초성 · 분야로 보기 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 초성 · 분야로 보기</span><h2>질환 목록</h2><p>질환마다 보는 진료과, 의료진, 예약으로 바로 이어져요.</p></div></div>
  {fbtns("dzList", "c", cho_opts, "cho filt")}
  <div style="margin-top:12px">{fbtns("dzList", "t", cat_opts)}</div>
  <div class="dzs" id="dzList" style="margin-top:24px">{dz_list}</div>
  <p class="note" data-empty="dzList" hidden style="margin-top:16px">이 조건에 맞는 질환이 아직 없어요. 목록은 홈 '증상으로 찾아보세요'의 21개로 시작했고, 전체 목록은 <span class="tbd">미정</span></p>
</section>

<!-- ③ 질환 페이지 틀 -->
<section class="blk" id="ex">
  <div class="blk-h"><div><span class="no">③ 질환 페이지 틀</span><h2>예시 · 열성경련</h2><p>질환 하나를 누르면 이 순서로 보여요. 의학 내용은 의료진 감수 후 채워요.</p></div></div>
  <div class="seg" role="tablist">
    <button role="tab" aria-selected="true" data-tab="g">보호자용</button>
    <button role="tab" aria-selected="false" data-tab="k">아이와 함께 읽기</button>
  </div>
  <div data-pane="g" style="margin-top:28px">
    <div class="grid2">
      {card("어떤 병인가요", "[질환 설명 자리 · 의료진 감수 전]", None)}
      {card("이런 모습이 보여요", "[흔한 증상 자리 · 의료진 감수 전]", None)}
      {card("언제 병원에 와야 하나요", "[바로 응급실로 와야 하는 경우 자리 · 의료진 감수 전] 판단이 어려우면 응급 상황 대처 페이지를 봐 주세요.", "emergency.html")}
      {card("진료와 검사", "[어떤 검사를 하는지 자리]  검사 전 준비는 진료 준비 가이드에서 볼 수 있어요.", "prepare.html")}
      {card("집에서 돌보기", "[집에서 지켜볼 것 자리 · 의료진 감수 전]", None)}
      {card("자주 묻는 질문", "[질문과 답 자리]", None)}
    </div>
    <div class="note" style="margin-top:16px"><b>감수</b> · 글쓴이와 감수 의료진 이름, 마지막 감수 날짜를 질환마다 표시해요. <span class="tbd">감수 방식 미정</span></div>
  </div>
  <div data-pane="k" hidden style="margin-top:28px" class="grid2">
    <div class="ph" style="height:240px;border-radius:var(--r)"></div>
    <div>
      <p class="calm">몸이 갑자기 떨려도, 네 잘못이 아니에요.</p>
      <p style="margin-top:16px;font-size:18px;line-height:1.8">[아이에게 읽어 주는 쉬운 문장 자리]<br>선생님이 왜 그런지 알아보고 도와줄 거예요.</p>
    </div>
  </div>
  <div class="tri">
    <a href="#"><small>이 질환을 보는 진료과</small><b>소아신경 <span class="tbd">분과 페이지 미정</span></b></a>
    <a href="doctor.html"><small>이 질환을 보는 의료진</small><b>[의료진 이름] 교수</b></a>
    <a href="#"><small>바로</small><b>진료예약</b></a>
  </div>
</section>
"""
page("diseases.html", "질환백과", "건강정보", ["건강정보", "질환백과"], "Health Library",
     "질환백과", "아이에게 흔한 질환을 쉬운 말로 풀고, 보는 진료과와 의료진으로 이어 드려요.", HEALTH_LNB, "질환백과",
     dz_body, script=FILTER_JS + TAB_JS)

# ---------------------------------------------------------------- 10. 성장 · 발달
AGES = [("a0", "0–2세", "신생아 · 영아"), ("a3", "3–5세", "유아"), ("a6", "6–12세", "어린이"), ("a13", "13–18세", "청소년")]
GROW_TOPICS = {
    "a0": [("몸이 자라요", "[키 · 몸무게 · 머리둘레 이야기 자리]"), ("움직임", "[뒤집기, 앉기, 걷기 이야기 자리]"),
           ("말과 소리", "[옹알이, 첫 말 이야기 자리]"), ("먹기와 잠", "[수유, 이유식, 잠 이야기 자리]")],
    "a3": [("몸이 자라요", "[키 · 몸무게 이야기 자리]"), ("말과 생각", "[문장으로 말하기 이야기 자리]"),
           ("친구와 놀이", "[함께 노는 법 이야기 자리]"), ("생활 습관", "[배변, 양치, 잠 이야기 자리]")],
    "a6": [("몸이 자라요", "[키 · 몸무게 이야기 자리]"), ("학교생활", "[집중, 학습 이야기 자리]"),
           ("마음과 관계", "[친구, 감정 이야기 자리]"), ("화면과 잠", "[스마트폰, 수면 이야기 자리]")],
    "a13": [("사춘기 변화", "[몸의 변화 이야기 자리]"), ("마음과 관계", "[감정, 친구, 가족 이야기 자리]"),
            ("잠과 운동", "[수면, 운동 이야기 자리]"), ("스스로 챙기는 건강", "[내 몸을 내가 아는 법 이야기 자리]")],
}
grow_cards = "".join(
    f'<div class="card" data-item data-a="{a}"><small style="color:var(--sub)">{lab}</small><b style="display:block;margin-top:4px">{t}</b><p style="font-size:14px;color:var(--sub);margin-top:6px">{d}</p></div>'
    for a, lab, _ in AGES for t, d in GROW_TOPICS[a])
age_opts = [("all", "전체 나이")] + [(a, f"{lab} · {s}", f"age-{a[1:]}") for a, lab, s in AGES]

grow_body = f"""
<!-- ① 나이 고르기 -->
<section class="blk">
  <span class="no">① 나이 고르기</span>
  <h2 style="font-size:24px;font-weight:700;margin-bottom:6px">우리 아이는 몇 살인가요?</h2>
  <p style="color:var(--sub);margin-bottom:18px">고르면 그 나이에 맞는 이야기만 남아요. 홈의 나이별 카드에서 들어오면 미리 골라져 있어요.</p>
  {fbtns("growList", "a", age_opts, "pick")}
</section>

<!-- ② 나이별 이야기 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 나이별 이야기</span><h2>이 나이에는 이렇게 자라요</h2><p>아이마다 속도가 달라요.</p></div></div>
  <div class="grid4" id="growList">{grow_cards}</div>
</section>

<!-- ③ 성장 기록 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 성장 기록</span><h2>키와 몸무게 기록해 보기</h2></div></div>
  <div class="grid2" style="align-items:center">
    <div class="ph" style="height:280px;border-radius:var(--r)"></div>
    <div>
      <p style="font-size:18px;font-weight:700">재 본 날의 키와 몸무게를 넣으면 그래프에 점이 찍혀요.</p>
      <p style="margin-top:8px;color:var(--sub)">기록은 이 기기에만 저장할지, 내 아이 차트와 이을지 <span class="tbd">미정</span></p>
      <div class="btns" style="margin-top:20px"><a class="btn pri" href="#">기록 시작하기</a><a class="btn" href="#">인쇄용 기록지</a></div>
    </div>
  </div>
</section>

<!-- ④ 상담이 필요할 때 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">④ 상담이 필요할 때</span><h2>걱정되면 물어보세요</h2><p>또래와 비교해 걱정되는 점이 있다면, 기다리기보다 한 번 상담받아 보는 게 좋아요.</p></div></div>
  <div class="grid3">
    {card("발달센터", "언어 · 운동 · 사회성 발달 평가", "#")}
    {card("성장 · 내분비 진료", "키 · 사춘기 · 체중 상담", "diseases.html")}
    {card("마음건강센터", "감정 · 행동 · 학교생활 상담", "dept.html")}
  </div>
  <div class="note" style="margin-top:16px"><b>이럴 땐 상담을 권해요</b> · [나이별 상담 권고 목록 자리 · 의료진 감수 전]</div>
</section>
"""
page("growth.html", "성장 · 발달", "건강정보", ["건강정보", "성장 · 발달"], "Growth &amp; Development",
     "성장 · 발달", "나이마다 어떻게 자라는지, 언제 상담받으면 좋은지 모았어요.", HEALTH_LNB, "성장 · 발달",
     grow_body, script=FILTER_JS)

# ---------------------------------------------------------------- 11. 예방접종
vac_body = f"""
<!-- ① 접종 일정 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">① 접종 일정</span><h2>나이별 접종 일정</h2><p>국가 표준 접종 일정을 따라요. 자주 묻는 접종만 골라 담았어요.</p></div></div>
  <div class="sched-wrap"><table class="sched vac">
    <thead><tr><th>접종 시기</th><th>백신</th><th>구분</th><th>새봄에서</th></tr></thead>
    <tbody>
      <tr><td class="d">[시기 자리]</td><td>[백신 이름 자리]</td><td>국가 필수</td><td><a href="#">예약</a></td></tr>
      <tr><td class="d">[시기 자리]</td><td>[백신 이름 자리]</td><td>국가 필수</td><td><a href="#">예약</a></td></tr>
      <tr><td class="d">[시기 자리]</td><td>[백신 이름 자리]</td><td>선택</td><td><a href="#">예약</a></td></tr>
      <tr><td class="d">[시기 자리]</td><td>[백신 이름 자리]</td><td>선택</td><td><a href="#">예약</a></td></tr>
    </tbody>
  </table></div>
  <p style="margin-top:10px;font-size:13px;color:var(--faint)">일정 출처와 갱신 날짜 표시 <span class="tbd">미정</span></p>
</section>

<!-- ② 접종하는 날 -->
<section class="blk">
  <span class="no">② 접종하는 날</span>
  <div class="seg" role="tablist" style="margin-top:6px">
    <button role="tab" aria-selected="true" data-tab="g">보호자용</button>
    <button role="tab" aria-selected="false" data-tab="k">아이와 함께 읽기</button>
  </div>
  <div data-pane="g" style="margin-top:28px" class="grid3">
    {card("가기 전에", "아이 수첩이나 접종 기록을 챙겨 주세요. 오늘 아이 컨디션을 의료진에게 알려 주세요.", None)}
    {card("맞는 동안", "안아 주거나 손을 잡아 주세요. 좋아하는 장난감이 도움이 돼요.", None)}
    {card("맞은 뒤에", "[접종 후 지켜볼 것 자리 · 의료진 감수 전]", None)}
  </div>
  <div data-pane="k" hidden style="margin-top:28px" class="grid2">
    <div class="ph" style="height:220px;border-radius:var(--r)"></div>
    <div>
      <p class="calm">주사는 몸이 병을 이기는 힘을 길러 줘요.</p>
      <p style="margin-top:16px;font-size:18px;line-height:1.8">따끔하고 금방 끝나요.<br>무서우면 엄마 아빠 손을 꼭 잡아요.</p>
      <div class="btns" style="margin-top:18px"><a class="btn" href="books.html#needle">주사 그림책 보기</a></div>
    </div>
  </div>
</section>

<!-- ③ 새봄 예방접종실 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 새봄에서 맞기</span><h2>예방접종실 이용 안내</h2></div></div>
  <div class="grid2">
    <div class="note"><b>운영 시간</b> · [미정]<br><b>위치</b> · [건물 · 층 미정]<br><b>예약</b> · 예약 필요 여부 <span class="tbd">미정</span></div>
    <div class="grid2">
      {card("접종 내역서 발급", "보호자 대리 발급 안내", "first-visit.html")}
      {card("접종 예약", "날짜와 시간 고르기", "#")}
    </div>
  </div>
</section>
"""
page("vaccines.html", "예방접종", "건강정보", ["건강정보", "예방접종"], "Vaccinations",
     "예방접종", "나이별 접종 일정과 접종하는 날 챙길 것을 모았어요.", HEALTH_LNB, "예방접종",
     vac_body, script=TAB_JS)

# ---------------------------------------------------------------- 12. 응급 상황 대처
SITS = [("fever", "열이 나요"), ("seizure", "몸이 떨리거나 경련해요"), ("breath", "숨쉬기 힘들어해요"),
        ("swallow", "무언가를 삼켰어요"), ("burn", "데었어요"), ("head", "머리를 부딪혔어요"),
        ("allergy", "먹고 나서 두드러기가 나요"), ("cut", "다쳐서 피가 나요")]
sit_cards = "".join(
    f'<article class="sit" id="{k}"><h3>{t}</h3>'
    f'<div class="lv"><span class="l1">바로 119</span><p>[이럴 때 · 의료진 감수 전]</p></div>'
    f'<div class="lv"><span class="l2">소아응급실로</span><p>[이럴 때 · 의료진 감수 전]</p></div>'
    f'<div class="lv"><span class="l3">진료 예약</span><p>[이럴 때 · 의료진 감수 전]</p></div>'
    f'<a class="more" href="videos.html">처치 영상 보기 →</a></article>' for k, t in SITS)

er_body = f"""
<!-- ① 지금 위급하면 -->
<section class="blk">
  <div class="sos">
    <div><b>숨을 쉬지 않거나 깨워도 반응이 없으면</b><p>먼저 119에 전화하세요. 이 페이지를 읽는 것보다 전화가 먼저예요.</p></div>
    <div class="sos-r"><a class="btn sos-b" href="tel:119">119 전화</a><a class="btn" href="#">소아응급실 전화 <span class="tbd">번호 미정</span></a></div>
  </div>
</section>

<!-- ② 상황별로 보기 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 상황별로 보기</span><h2>응급실에 가야 할까요?</h2><p>상황마다 세 단계로 나눠 알려 드려요.</p></div></div>
  <div class="chips" style="margin-bottom:20px">{"".join(f'<a href="#{k}">{t}</a>' for k, t in SITS)}</div>
  <div class="sits">{sit_cards}</div>
  <p class="note" style="margin-top:16px">판단이 어려우면 아이를 데리고 소아응급실로 오세요. 대상 연령 <span class="tbd">미정</span></p>
</section>

<!-- ③ 응급실에 오면 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 응급실에 오면</span><h2>도착해서 이렇게 진행돼요</h2></div></div>
  <div class="grid4">
    {card("1. 접수", "아이 이름과 증상을 알려 주세요.", None, "Step 1")}
    {card("2. 중증도 분류", "더 급한 아이부터 봐요. 순서가 바뀔 수 있어요.", None, "Step 2")}
    {card("3. 진료 · 검사", "필요한 검사를 하고 결과를 기다려요.", None, "Step 3")}
    {card("4. 귀가 · 입원", "집에서 돌보는 법을 안내받거나 입원해요.", None, "Step 4")}
  </div>
  <div class="btns" style="margin-top:20px"><a class="btn" href="tour.html#e">아이와 응급실 미리 보기</a></div>
</section>

<!-- ④ 미리 챙겨 두기 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">④ 미리 챙겨 두기</span><h2>응급 연락 카드</h2><p>냉장고나 지갑에 넣어 두는 카드예요.</p></div></div>
  <div class="grid2" style="align-items:center">
    <div class="ph" style="height:200px;border-radius:var(--r)"></div>
    <div><div class="btns"><a class="btn pri" href="#">카드 만들기</a><a class="btn" href="#">인쇄하기</a></div>
    <p style="margin-top:12px;color:var(--sub)">보호자 교실의 응급처치 실습 일정은 <a href="column.html#class" style="text-decoration:underline">보호자 칼럼</a>에서 볼 수 있어요.</p></div>
  </div>
</section>
"""
page("emergency.html", "응급 상황 대처", "건강정보", ["건강정보", "응급 상황 대처"], "When It's Urgent",
     "응급 상황 대처", "갑자기 아이가 아플 때, 집에서 할 일과 응급실에 와야 할 때를 알려 드려요.", HEALTH_LNB, "응급 상황 대처",
     er_body)

# ---------------------------------------------------------------- 13. 마음건강 자료
def res(aud, kind, title, desc):
    return (f'<article class="card" data-item data-a="{aud}"><div class="ph" style="height:120px;border-radius:12px;margin-bottom:14px"></div>'
            f'<small style="color:var(--sub)">{kind}</small><b style="display:block;margin-top:4px">{title} <span class="tbd">가제</span></b>'
            f'<p style="font-size:14px;color:var(--sub);margin-top:6px">{desc}</p>'
            f'<div class="btns" style="margin-top:14px"><a class="btn" href="#">내려받기</a></div></article>')

mind_res = "".join([
    res("p", "대화 카드", "오늘 기분 어땠어?", "저녁 식탁에서 하나씩 뽑아 묻는 질문 카드"),
    res("p", "안내문", "아이가 말을 줄였을 때", "다그치지 않고 말을 거는 법"),
    res("p k", "활동지", "내 기분 날씨", "오늘 마음을 날씨 그림으로 표시해요"),
    res("k", "활동지", "걱정 상자", "걱정을 적어 상자에 넣어 두는 활동"),
    res("t", "안내문", "학교 선생님께", "치료 중인 학생을 교실에서 돕는 법"),
    res("t", "대화 카드", "교실 마음 체크인", "수업 시작 전에 쓰는 짧은 질문"),
    res("y", "활동지", "잠 일기", "잠든 시간과 그날 기분을 적어요"),
    res("y", "안내문", "말하기 어려울 때", "어른에게 먼저 꺼내는 첫 문장 예시"),
])
aud_opts = [("all", "모두"), ("p", "보호자"), ("k", "아이와 함께"), ("t", "선생님"), ("y", "10대 본인")]

mind_body = f"""
<!-- ① 지금 많이 힘들다면 -->
<section class="blk">
  <div class="note" style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:center">
    <div><b style="font-size:18px;display:block">지금 많이 힘들다면</b><p style="margin-top:4px">자료보다 사람이 먼저예요. 바로 연락할 곳 <span class="tbd">번호 미정</span></p></div>
    <div class="btns"><a class="btn pri" href="dept.html">마음건강센터</a><a class="btn" href="teens.html">10대 공간</a></div>
  </div>
</section>

<!-- ② 누구를 위한 자료 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 자료 고르기</span><h2>누가 쓰는 자료인가요?</h2><p>마음건강센터 의료진이 만든 자료를 내려받아 써요.</p></div></div>
  {fbtns("mindList", "a", aud_opts)}
  <div class="grid4" id="mindList" style="margin-top:24px">{mind_res}</div>
  <p style="margin-top:16px;font-size:13px;color:var(--faint)">자료 제목과 형식은 모두 자리표시예요. 실제 목록은 <span class="tbd">미정</span></p>
</section>

<!-- ③ 같이 쓰는 법 -->
<section class="blk">
  <span class="no">③ 쓰기 전에</span>
  <div class="seg" role="tablist" style="margin-top:6px">
    <button role="tab" aria-selected="true" data-tab="g">보호자용</button>
    <button role="tab" aria-selected="false" data-tab="k">아이와 함께 읽기</button>
  </div>
  <div data-pane="g" style="margin-top:28px" class="grid3">
    {card("편한 때에", "차 안, 잠들기 전처럼 마주 보지 않아도 되는 때가 좋아요.", None)}
    {card("고치려 하지 말고", "먼저 \"그랬구나\" 하고 들어 주세요.", None)}
    {card("오래 이어지면", "같은 걱정이 오래 이어지면 상담을 권해요.", "dept.html")}
  </div>
  <div data-pane="k" hidden style="margin-top:28px">
    <p class="calm">어떤 기분이든 다 괜찮아요.</p>
    <p style="margin-top:16px;font-size:18px;line-height:1.8">[아이에게 읽어 주는 쉬운 문장 자리]<br>오늘 기분을 색깔로 골라 볼까요?</p>
  </div>
</section>
"""
page("mind.html", "마음건강 자료", "건강정보", ["건강정보", "마음건강 자료"], "Mind Resources",
     "마음건강 자료", "보호자, 선생님, 10대가 직접 쓰는 대화 카드와 활동지를 모았어요.", HEALTH_LNB, "마음건강 자료",
     mind_body, script=FILTER_JS + TAB_JS)

# ---------------------------------------------------------------- 14. 건강 영상
def vid(topic, title, who, mins):
    return (f'<article class="book" data-item data-t="{topic}"><div class="ph"></div>'
            f'<div class="b"><small>{who}</small><h3>{title} <span class="tbd">가제</span></h3>'
            f'<div class="days"><span>자막</span><span>{mins}</span></div>'
            f'<div class="btns"><a class="pri" href="#">보기</a><a href="#">대본 읽기</a></div></div></article>')
vids = "".join([
    vid("er", "아이 열, 집에서 지켜볼 것", "[의료진 이름] 교수", "4분"),
    vid("er", "경련할 때 보호자가 할 일", "[의료진 이름] 교수", "3분"),
    vid("grow", "키 크는 습관", "[의료진 이름] 교수", "6분"),
    vid("grow", "말이 늦은 것 같을 때", "[의료진 이름] 교수", "5분"),
    vid("vac", "예방접종 전날과 당일", "[간호사 이름]", "3분"),
    vid("mind", "아이와 마음 이야기 시작하기", "이서하 교수", "7분"),
    vid("mind", "10대와 대화하는 법", "[의료진 이름] 교수", "6분"),
    vid("talk", "새봄 건강강좌 다시 보기", "[강연 의료진]", "[미정]"),
])
vid_opts = [("all", "전체"), ("er", "응급처치"), ("grow", "성장 · 발달"), ("vac", "예방접종"), ("mind", "마음건강"), ("talk", "건강강좌")]

vid_body = f"""
<!-- ① 대표 영상 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div class="ph" style="height:320px;border-radius:var(--r)"></div>
    <div>
      <span class="no">① 이번 주 영상</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">[대표 영상 제목 자리]</h2>
      <p style="margin-top:12px;color:var(--sub)">새봄 의료진이 직접 설명해요. 모든 영상에 자막과 대본을 함께 둬요.</p>
      <p style="margin-top:8px;font-size:13px;color:var(--faint)">수어 통역 영상 <span class="tbd">미정</span></p>
    </div>
  </div>
</section>

<!-- ② 주제별 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 주제별로 보기</span><h2>건강 영상</h2></div></div>
  {fbtns("vidList", "t", vid_opts)}
  <div class="grid4" id="vidList" style="margin-top:24px">{vids}</div>
  <p style="margin-top:16px;font-size:13px;color:var(--faint)">영상 제목, 길이, 출연자는 모두 자리표시예요. 아이용 영상은 <a href="books.html" style="text-decoration:underline">그림책 · 영상</a>에 따로 있어요.</p>
</section>
"""
page("videos.html", "건강 영상", "건강정보", ["건강정보", "건강 영상"], "Health Videos",
     "건강 영상", "보호자가 보는 짧은 건강 영상이에요. 응급처치, 성장, 마음건강을 다뤄요.", HEALTH_LNB, "건강 영상",
     vid_body, script=FILTER_JS)

# ---------------------------------------------------------------- 15. 보호자 칼럼
def col(tag, title, who):
    return (f'<a class="card" data-item data-t="{tag}" href="#"><div class="ph" style="height:150px;border-radius:12px;margin-bottom:14px"></div>'
            f'<small style="color:var(--sub)">{dict(col_opts)[tag]}</small><b style="display:block;margin-top:4px">[칼럼 제목 자리] {title}</b>'
            f'<p style="font-size:13px;color:var(--faint);margin-top:8px">{who} · 날짜</p></a>')
col_opts = [("all", "전체"), ("care", "아플 때 돌보기"), ("stay", "입원 · 수술"), ("grow", "성장 · 생활"), ("mind", "마음"), ("sib", "형제자매 · 가족")]
cols = "".join([
    col("care", "아이 열, 몇 도부터 걱정해야 할까요", "[의료진 이름] 교수"),
    col("stay", "입원 첫날, 보호자가 챙길 것", "[간호사 이름]"),
    col("stay", "수술 전날 밤 아이에게 해 줄 말", "[의료진 이름] 교수"),
    col("grow", "잠투정이 길어질 때", "[의료진 이름] 교수"),
    col("mind", "아이가 \"학교 가기 싫어\"라고 할 때", "이서하 교수"),
    col("sib", "아픈 아이의 형제자매 마음", "[의료사회복지사 이름]"),
])

col_body = f"""
<!-- ① 대표 칼럼 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div class="ph" style="height:300px;border-radius:var(--r)"></div>
    <div>
      <span class="no">① 이번 달 칼럼</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">[대표 칼럼 제목 자리]</h2>
      <p style="margin-top:12px;color:var(--sub)">[첫 문단 미리 보기 자리]</p>
      <p style="margin-top:14px;font-size:14px;font-weight:600">[글쓴이] · 소속 · 날짜</p>
      <div class="btns" style="margin-top:20px"><a class="btn pri" href="#">읽기</a></div>
    </div>
  </div>
</section>

<!-- ② 주제별 칼럼 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 주제별로 보기</span><h2>보호자 칼럼</h2><p>새봄 의료진, 간호사, 의료사회복지사가 보호자에게 쓰는 글이에요.</p></div></div>
  {fbtns("colList", "t", col_opts)}
  <div class="grid3" id="colList" style="margin-top:24px">{cols}</div>
  <p class="note" data-empty="colList" hidden style="margin-top:16px">이 주제 글은 아직 없어요.</p>
</section>

<!-- ③ 보호자 교실 -->
<section class="blk" id="class">
  <div class="blk-h"><div><span class="no">③ 보호자 교실</span><h2>직접 배우는 보호자 교실</h2><p>모여서 배우는 교실과 온라인 교실을 함께 운영해요.</p></div></div>
  <div class="grid3">
    {card("응급처치 실습", "일정 · 장소 · 정원 [미정]", "#", "현장 교실")}
    {card("신생아 돌보기", "일정 · 장소 · 정원 [미정]", "#", "현장 교실")}
    {card("10대 자녀와 대화하기", "일정 [미정]", "#", "온라인 교실")}
  </div>
  <div class="note" style="margin-top:16px"><b>신청</b> · 신청 방법과 비용 <span class="tbd">미정</span></div>
</section>
"""
page("column.html", "보호자 칼럼", "건강정보", ["건강정보", "보호자 칼럼"], "Parent Column",
     "보호자 칼럼", "아이를 돌보는 보호자에게 새봄 사람들이 쓰는 글과 보호자 교실이에요.", HEALTH_LNB, "보호자 칼럼",
     col_body, script=FILTER_JS)


# ================================================================ 새봄 소개
ABOUT_LNB = [("인사말 · 비전", "greeting.html"), ("대학과 의료재단", "structure.html"), ("온마루 그룹", "group.html"),
             ("연구 · 임상시험", "research.html"), ("교육", "education.html"), ("소식 · 공지", "news.html"),
             ("후원 · 자원봉사", "give.html"), ("직업 인터뷰", "interview.html"), ("채용", "careers.html")]

def about(fname, title, en, lead, body, script=""):
    page(fname, title, "새봄 소개", ["새봄 소개", title], en, title, lead, ABOUT_LNB, title, body, script=script)

def stat(num, label, desc):
    return f'<div class="card ab-stat"><b>{num}</b><h3>{label}</h3><p>{desc}</p></div>'

# ---------------------------------------------------------------- 16. 인사말 · 비전
greet_body = f"""
<!-- ① 병원장 인사말 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <img src="images/photos/B-01.webp" alt="새봄대학교병원 병원장 이서하" style="display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;object-position:50% 0;border-radius:var(--r);background:var(--brand-soft)">
    <div>
      <span class="no">① 병원장 인사말</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">아이가 병원에 오는 날도, 무섭지 않은 하루여야 합니다</h2>
      <p style="margin-top:12px;color:var(--sub)">새봄대학교병원은 2012년 세종에서 문을 연 소아 중점 대학병원입니다. 저희는 아이를 작은 어른으로 보지 않습니다. 아이의 몸에 맞는 장비와 약, 아이의 속도에 맞는 설명, 아이의 눈높이에 맞는 공간을 갖추는 일부터 시작했습니다.<br><br>아픈 아이 곁에는 늘 지친 가족이 있습니다. 그래서 진료실 밖의 하루까지 함께 살피려 합니다. 처음 오는 날의 낯섦, 입원하는 밤의 걱정, 퇴원한 뒤의 막막함까지 혼자 견디지 않도록 곁에 있겠습니다.<br><br>태어나서 열여덟 살이 될 때까지, 아이가 자라는 모든 계절에 새봄대학교병원이 함께하겠습니다.<br><br>새봄대학교병원장 이서하</p>
      <p style="margin-top:18px;font-weight:700">새봄대학교병원 병원장 이서하</p>
      <p style="font-size:14px;color:var(--sub)">소아청소년정신과 교수</p>
      <div class="btns" style="margin-top:20px"><a class="btn" href="doctor.html">원장 프로필 보기</a></div>
    </div>
  </div>
</section>

<!-- ② 비전 · 미션 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 비전 · 미션</span><h2>새봄이 바라보는 곳</h2></div></div>
  <div class="grid2">
    <div class="card"><small style="color:var(--sub)">비전</small><b style="display:block;margin-top:4px;font-size:20px">한 아이의 열여덟 해를 함께하는 병원</b></div>
    <div class="card"><small style="color:var(--sub)">미션</small><b style="display:block;margin-top:4px;font-size:20px">아이의 몸과 마음, 그리고 가족을 함께 돌봅니다</b></div>
  </div>
  <p class="note" style="margin-top:16px"><b>영문 슬로건</b> · Saebom University Hospital — Spring for every child</p>
</section>

<!-- ③ 이름 이야기 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div>
      <span class="no">③ 이름 이야기</span>
      <h2 style="font-size:24px;font-weight:700;letter-spacing:-.03em">왜 '새봄'인가요?</h2>
      <p style="margin-top:12px;color:var(--sub)">새봄은 '다시 오는 봄'이에요. 겨울처럼 길고 추운 치료를 지나는 아이에게도 봄은 다시 옵니다. 그 봄이 올 때까지 곁을 지키겠다는 약속을 이름에 담았어요.</p>
    </div>
    <div class="ph" style="height:240px;border-radius:var(--r)"></div>
  </div>
</section>

<!-- ④ 숫자로 보는 새봄 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">④ 숫자로 보는 새봄</span><h2>새봄대학교병원은</h2><p>2026년 12월 기준이에요.</p></div></div>
  <div class="grid4">
    {stat("[미정]", "개원", "문을 연 해")}
    {stat("[미정]", "병상", "입원 병상 수")}
    {stat("[미정]", "소아 세부분과", "아이의 몸을 나눠 깊게 봐요")}
    {stat("[미정]", "소아 전문 교수", "대학 교수진이 직접 진료해요")}
  </div>
</section>

<!-- ⑤ 걸어온 길 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑤ 걸어온 길</span><h2>연혁</h2></div></div>
  <ol class="ab-time">
    <li><b>2012</b><p>세종에서 개원 · 병원학교 문을 열다</p></li>
    <li><b>2016</b><p>소아응급의료센터 365일 24시간 운영 시작</p></li>
    <li><b>2019</b><p>신생아집중치료센터 확장 · 마음건강센터 개소</p></li>
    <li><b>2026</b><p>하반기, 새봄대학교와 함께 온마루 그룹 합류</p></li>
  </ol>
</section>
"""
about("greeting.html", "인사말 · 비전", "Welcome", "병원장 인사말과 새봄대학교병원이 바라보는 곳이에요.", greet_body)

# ---------------------------------------------------------------- 17. 대학과 의료재단
struct_body = f"""
<!-- ① 운영 구조 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">① 운영 구조</span><h2>대학과 의료재단이 함께 운영해요</h2><p>새봄대학교병원은 새봄대학교 소속 대학병원이에요. 병원 운영은 온마루 의료재단이 새봄대학교와 함께 맡아요.</p></div></div>
  <div class="ab-tree" role="img" aria-label="온마루 학교법인이 새봄대학교를, 온마루 의료재단이 새봄대학교와 함께 새봄대학교병원을 운영합니다. 모두 온마루 그룹 계열입니다.">
    <div class="ab-row">
      <div class="ab-node">온마루 학교법인<small>새봄대학교 운영</small></div>
      <div class="ab-node">온마루 의료재단<small>병원 운영</small></div>
    </div>
    <div class="ab-row">
      <div class="ab-node">새봄대학교<small>교육 · 연구</small></div>
      <div class="ab-node on">새봄대학교병원<small>소아 중점 대학병원</small></div>
    </div>
  </div>
  <p class="note" style="margin-top:16px"><b>합류</b> · 새봄대학교와 새봄대학교병원은 2026년 하반기에 함께 온마루 그룹에 합류했어요.</p>
</section>

<!-- ② 이사장 · 병원장 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 이끄는 사람</span><h2>이사장 · 병원장</h2></div></div>
  <div class="grid2">
    <div class="card"><div class="ph" style="aspect-ratio:1/1;border-radius:12px;margin-bottom:14px"></div><small style="color:var(--sub)">새봄대학교 이사장</small><b style="display:block;margin-top:4px;font-size:20px">장은서</b><p style="font-size:14px;color:var(--sub);margin-top:6px">배움이 한 사람의 하루를 바꾸는 곳을 만들겠습니다.</p></div>
    <div class="card"><img src="images/photos/B-01.webp" alt="새봄대학교병원 병원장 이서하" style="display:block;width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;object-position:50% 0;border-radius:12px;margin-bottom:14px;background:var(--brand-soft)"><small style="color:var(--sub)">새봄대학교병원 병원장</small><b style="display:block;margin-top:4px;font-size:20px">이서하</b><p style="font-size:14px;color:var(--sub);margin-top:6px">아이가 병원에 오는 날도, 무섭지 않은 하루여야 합니다.</p><div class="btns" style="margin-top:12px"><a class="btn" href="greeting.html">인사말 보기</a></div></div>
  </div>
</section>

<!-- ③ 대학병원이 하는 세 가지 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 대학병원이라서</span><h2>진료 · 연구 · 교육</h2></div></div>
  <div class="grid3">
    {card("진료", "소아청소년과 분과와 전문센터", "dept.html")}
    {card("연구 · 임상시험", "아이를 위한 연구와 임상시험", "research.html")}
    {card("교육", "전공의 수련과 학생 실습", "education.html")}
  </div>
</section>

<!-- ④ 조직도 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">④ 조직도</span><h2>병원 조직도</h2></div></div>
  <div class="ph" style="height:260px;border-radius:var(--r)"></div>
</section>
"""
about("structure.html", "대학과 의료재단", "University &amp; Foundation", "새봄대학교와 온마루 의료재단이 병원을 함께 운영하는 구조예요.", struct_body)

# ---------------------------------------------------------------- 18. 온마루 그룹
group_body = f"""
<!-- ① 온마루 그룹 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div>
      <span class="no">① 온마루 그룹</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">하루의 모든 순간을, 기분 좋게</h2>
      <p style="margin-top:12px;color:var(--sub)">새봄대학교병원은 2026년 하반기 새봄대학교와 함께 온마루 그룹에 합류했어요. 병원 운영은 온마루 의료재단이 맡아요.</p>
      <div class="btns" style="margin-top:20px"><a class="btn" href="https://onmaru-group.pages.dev" target="_blank" rel="noopener">온마루 그룹 사이트</a></div>
    </div>
    <div class="ph" style="height:260px;border-radius:var(--r)"></div>
  </div>
</section>

<!-- ② 함께 지키는 가치 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 함께 지키는 가치</span><h2>안전 · 투명함 · 배려</h2><p>온마루 그룹의 공통 가치예요. 병원에서는 이렇게 지켜요.</p></div></div>
  <div class="grid3">
    <div class="card"><small style="color:var(--sub)">01</small><b style="display:block;margin-top:4px;font-size:20px">안전</b><p style="font-size:14px;color:var(--sub);margin-top:6px">모든 일의 시작은 안전입니다. 이상하면 직급과 상관없이 누구든 멈출 수 있습니다.</p><p class="ab-how">병원에서는: 수술과 투약 전, 아이 이름과 생년월일을 보호자와 함께 한 번 더 확인해요.</p></div>
    <div class="card"><small style="color:var(--sub)">02</small><b style="display:block;margin-top:4px;font-size:20px">투명함</b><p style="font-size:14px;color:var(--sub);margin-top:6px">작은 일도 숨기지 않고 먼저 알립니다. 따로 묻지 않아도 알 수 있게 합니다.</p><p class="ab-how">병원에서는: 검사 결과와 진료비를 보호자가 묻기 전에 먼저 쉬운 말로 설명해요.</p></div>
    <div class="card"><small style="color:var(--sub)">03</small><b style="display:block;margin-top:4px;font-size:20px">배려</b><p style="font-size:14px;color:var(--sub);margin-top:6px">부탁받기 전에 먼저 다가갑니다. 오늘 이 사람의 하루가 어땠을지 먼저 헤아립니다.</p><p class="ab-how">병원에서는: 긴 입원을 하는 아이의 형제자매와 보호자의 하루도 함께 챙겨요.</p></div>
  </div>
</section>

<!-- ③ 그룹과 이어진 이야기 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 그룹과 이어진 이야기</span><h2>새봄에서 실습하는 이안 씨</h2></div></div>
  <div class="grid2" style="align-items:center">
    <div class="ph" style="height:240px;border-radius:var(--r)"></div>
    <div>
      <p style="color:var(--sub)">MODE 매거진에 나오는 서이안 씨가 새봄대학교병원 소아청소년정신과에서 실습하고 있어요.</p>
      <p class="note" style="margin-top:14px">교육대학원 아동심리 전공 · 2026년 12월부터 실습 중</p>
    </div>
  </div>
</section>
"""
about("group.html", "온마루 그룹", "Onmaru Group", "새봄대학교병원이 함께할 온마루 그룹과 공통 가치예요.", group_body)

# ---------------------------------------------------------------- 19. 연구 · 임상시험
def paper():
    return '<article class="paper-c" data-item><div class="ph"></div><div><span class="tbd">SCI 여부 미정</span><h4>[논문 제목 자리]</h4><p>저자 · 학술지 · 발행연월</p></div></article>'

def trial(area, title):
    return (f'<div class="dz"><div><small>{area}</small><h3>[임상시험 이름 자리] {title}</h3></div><p>모집 상태 [미정]</p>'
            f'<div class="dz-l"><a class="pri" href="#">자세히 보기</a><a href="#">참여 문의</a></div></div>')

res_body = f"""
<!-- ① 연구가 바꾼 한 아이의 이야기 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div class="ph" style="height:320px;border-radius:var(--r)"></div>
    <div>
      <span class="no">① 연구가 바꾼 한 아이의 이야기</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">[이야기 제목 미정]</h2>
      <p style="margin-top:12px;color:var(--sub)">[연구 성과 한 건을 한 아이의 이야기로 풀어 쓰는 자리]</p>
      <div class="btns" style="margin-top:20px"><a class="btn pri" href="#">이야기 읽기</a></div>
    </div>
  </div>
</section>

<!-- ② 연구 분야 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 연구 분야</span><h2>새봄이 연구하는 것</h2></div></div>
  <div class="grid4">
    {card("[연구 분야 미정]", "연구팀 · 대표 연구 [미정]")}
    {card("[연구 분야 미정]", "연구팀 · 대표 연구 [미정]")}
    {card("[연구 분야 미정]", "연구팀 · 대표 연구 [미정]")}
    {card("[연구 분야 미정]", "연구팀 · 대표 연구 [미정]")}
  </div>
</section>

<!-- ③ 논문 · 성과 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 논문 · 성과</span><h2>최근 논문</h2></div><a class="more" href="#">전체 보기 →</a></div>
  <div class="grid2">{paper()}{paper()}{paper()}{paper()}</div>
</section>

<!-- ④ 임상시험 -->
<section class="blk" id="trials">
  <div class="blk-h"><div><span class="no">④ 임상시험</span><h2>참여할 수 있는 임상시험</h2><p>참여는 보호자와 아이가 함께 설명을 듣고 정해요.</p></div></div>
  <div class="dzs">{trial("[분야]", "")}{trial("[분야]", "")}</div>
  <div class="grid2" style="margin-top:16px">
    {card("보호자용 설명", "임상시험이 무엇인지, 참여와 중단은 어떻게 하는지 [내용 미정]", None, "보호자용")}
    {card("아이와 함께 읽는 설명", "쉬운 말과 그림으로 보는 설명 [내용 미정]", None, "아이와 함께 읽기")}
  </div>
  <p class="note" style="margin-top:16px"><b>문의</b> · 임상시험 상담 연락처 <span class="tbd">미정</span></p>
</section>

<!-- ⑤ 연구 지원 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑤ 연구 지원</span><h2>연구자를 위한 안내</h2></div></div>
  <div class="grid3">
    {card("연구윤리심의", "심의 절차 · 양식 [미정]")}
    {card("공동연구", "새봄대학교와 함께하는 연구 [미정]")}
    {card("연구 시설", "연구소 · 실험실 [미정]")}
  </div>
</section>
"""
about("research.html", "연구 · 임상시험", "Research &amp; Clinical Trials", "대학병원이라서 할 수 있는 연구와, 아이가 참여할 수 있는 임상시험이에요.", res_body)

# ---------------------------------------------------------------- 20. 교육
edu_body = f"""
<!-- ① 교육 소개 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div>
      <span class="no">① 교육 소개</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">아이를 볼 사람을 키웁니다</h2>
      <p style="margin-top:12px;color:var(--sub)">새봄대학교와 함께 전공의를 수련하고, 학생들이 실습하는 병원이에요.</p>
    </div>
    <div class="ph" style="height:260px;border-radius:var(--r)"></div>
  </div>
</section>

<!-- ② 전공의 수련 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 전공의 수련</span><h2>전공의</h2></div></div>
  <div class="grid3">
    {card("수련 과정", "수련하는 과 · 연차별 과정 [미정]")}
    {card("모집", "정원 · 모집 시기 [미정]")}
    {card("수련 환경", "당직 · 교육 시간 · 지원 [미정]")}
  </div>
</section>

<!-- ③ 학생 실습 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 학생 실습</span><h2>학생 실습</h2><p>새봄대학교와 함께 의과대학 · 간호대학 · 대학원 학생의 실습을 맡아요.</p></div></div>
  <div class="grid3">
    {card("[학과 미정]", "실습 기간 · 인원 [미정]", None, "실습")}
    {card("[학과 미정]", "실습 기간 · 인원 [미정]", None, "실습")}
    {card("[학과 미정]", "실습 기간 · 인원 [미정]", None, "실습")}
  </div>
  <div class="note" style="margin-top:16px"><b>아이와 만나는 실습</b> · 아이를 만나는 실습은 보호자 동의를 받고, 담당 선생님과 함께해요. 자세한 기준 <span class="tbd">미정</span></div>
</section>

<!-- ④ 의료인 연수 · 학술행사 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">④ 연수 · 학술행사</span><h2>의료인을 위한 교육</h2></div><a class="more" href="news.html#event">행사 소식 →</a></div>
  <div class="grid2">
    {card("[연수 과정 이름 자리]", "대상 · 일정 [미정]", "#", "연수")}
    {card("[학술행사 이름 자리]", "일정 · 장소 [미정]", "#", "학술행사")}
  </div>
</section>

<!-- ⑤ 문의 -->
<section class="blk">
  <div class="note"><b>교육 문의</b> · 담당 부서와 연락처 <span class="tbd">미정</span></div>
</section>
"""
about("education.html", "교육", "Education", "전공의 수련, 학생 실습, 의료인 연수를 안내해요.", edu_body)

# ---------------------------------------------------------------- 21. 소식 · 공지
def nw(t, label):
    return (f'<a class="dz" data-item data-t="{t}" href="#"><div><small>{label}</small><h3>[글 제목 자리]</h3></div><p>날짜</p></a>')
news_opts = [("all", "전체"), ("notice", "공지", "notice"), ("news", "병원 소식", "news"), ("press", "언론 보도", "press"), ("event", "행사", "event")]
news_items = "".join([nw("notice", "공지"), nw("notice", "공지"), nw("news", "병원 소식"), nw("news", "병원 소식"),
                      nw("press", "언론 보도"), nw("event", "행사")])
news_body = f"""
<!-- ① 꼭 보실 공지 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">① 꼭 보실 공지</span><h2>진료 변경 · 휴진</h2></div></div>
  <div class="note"><b>[공지 제목 자리]</b> · 진료 일정 변경 안내 · 날짜</div>
</section>

<!-- ② 소식 목록 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 소식 목록</span><h2>새봄 소식</h2></div></div>
  {fbtns("newsList", "t", news_opts)}
  <div class="sch" style="margin-top:16px"><input type="search" placeholder="제목으로 찾기 (검색은 아직 동작하지 않아요)" aria-label="소식 검색"></div>
  <div class="dzs" id="newsList" style="margin-top:24px">{news_items}</div>
  <p class="note" data-empty="newsList" hidden style="margin-top:16px">이 종류 소식은 아직 없어요.</p>
</section>

<!-- ③ 건강정보 바로가기 -->
<section class="blk">
  <div class="grid2">
    {card("보호자 칼럼", "새봄 사람들이 보호자에게 쓰는 글", "column.html")}
    {card("건강 영상", "의료진이 알려 주는 짧은 영상", "videos.html")}
  </div>
</section>
"""
about("news.html", "소식 · 공지", "News", "진료 변경, 병원 소식, 언론 보도, 행사를 모아 봐요.", news_body, script=FILTER_JS)

# ---------------------------------------------------------------- 22. 후원 · 자원봉사
give_body = f"""
<!-- ① 후원이 하는 일 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">① 후원이 하는 일</span><h2>후원은 이런 곳에 쓰여요</h2><p>보내 주신 마음은 아이와 가족에게 이렇게 쓰여요.</p></div></div>
  <div class="grid3">
    {card("[쓰이는 곳 미정]", "예: 치료비 지원, 병원학교, 놀이 프로그램", None, None, "사진")}
    {card("[쓰이는 곳 미정]", "설명 [미정]", None, None, "사진")}
    {card("[쓰이는 곳 미정]", "설명 [미정]", None, None, "사진")}
  </div>
</section>

<!-- ② 후원 방법 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 후원 방법</span><h2>함께하는 방법</h2></div></div>
  <div class="grid4">
    {card("정기 후원", "방법 [미정]", "#")}
    {card("일시 후원", "방법 [미정]", "#")}
    {card("물품 후원", "받는 물품 [미정]", "#")}
    {card("기업 · 단체 후원", "문의 [미정]", "#")}
  </div>
  <div class="btns" style="margin-top:20px"><a class="btn pri" href="#">후원 신청</a><a class="btn" href="#">기부금 영수증</a></div>
  <p class="note" style="margin-top:16px"><b>후원 계좌 · 연락처</b> <span class="tbd">미정</span></p>
</section>

<!-- ③ 자원봉사 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 자원봉사</span><h2>자원봉사</h2><p>아이 곁에서 시간을 나눠 주실 분을 기다려요.</p></div></div>
  <div class="grid3">
    {card("[봉사 분야 미정]", "활동 내용 · 시간 [미정]", None, "자원봉사")}
    {card("[봉사 분야 미정]", "활동 내용 · 시간 [미정]", None, "자원봉사")}
    {card("[봉사 분야 미정]", "활동 내용 · 시간 [미정]", None, "자원봉사")}
  </div>
  <div class="note" style="margin-top:16px"><b>아이를 만나는 봉사</b> · 시작 전에 확인하는 것과 교육 <span class="tbd">미정</span></div>
</section>

<!-- ④ 후원금 사용 보고 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">④ 사용 보고</span><h2>후원금이 쓰인 곳</h2><p>모인 돈과 쓴 곳을 해마다 알려 드려요.</p></div><a class="more" href="news.html">소식 보기 →</a></div>
  <div class="ph" style="height:200px;border-radius:var(--r)"></div>
</section>
"""
about("give.html", "후원 · 자원봉사", "Give &amp; Volunteer", "아이들과 가족을 돕는 후원과 자원봉사를 안내해요.", give_body)

# ---------------------------------------------------------------- 23. 채용
def job(t, label, title):
    return (f'<a class="dz" data-item data-t="{t}" href="#"><div><small>{label}</small><h3>[공고 제목 자리] {title}</h3></div>'
            f'<p>접수 기간 [미정]</p></a>')
job_opts = [("all", "전체"), ("doc", "의사직"), ("nurse", "간호직"), ("health", "보건직"), ("admin", "행정직"), ("res", "연구직")]
jobs = "".join([job("doc", "의사직", ""), job("nurse", "간호직", ""), job("health", "보건직", ""),
                job("admin", "행정직", ""), job("res", "연구직", "")])
career_body = f"""
<!-- ① 함께 일할 사람 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div>
      <span class="no">① 함께 일할 사람</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">[채용 첫 문장 자리]</h2>
      <p style="margin-top:12px;color:var(--sub)">[새봄이 찾는 사람 미정]</p>
    </div>
    <div class="ph" style="height:260px;border-radius:var(--r)"></div>
  </div>
</section>

<!-- ② 채용 공고 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 채용 공고</span><h2>지금 모집 중</h2><p>공고는 모두 자리표시예요.</p></div></div>
  {fbtns("jobList", "t", job_opts)}
  <div class="dzs" id="jobList" style="margin-top:24px">{jobs}</div>
  <p class="note" data-empty="jobList" hidden style="margin-top:16px">이 직군 공고는 지금 없어요.</p>
</section>

<!-- ③ 채용 절차 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 채용 절차</span><h2>이렇게 진행돼요</h2><p></p></div></div>
  <div class="steps">
    <div class="step"><h3>[단계 미정]</h3><p>설명 [미정]</p></div>
    <div class="step"><h3>[단계 미정]</h3><p>설명 [미정]</p></div>
    <div class="step"><h3>[단계 미정]</h3><p>설명 [미정]</p></div>
  </div>
</section>

<!-- ④ 일하는 환경 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">④ 일하는 환경</span><h2>복지 · 교육</h2></div></div>
  <div class="grid3">
    {card("[복지 항목 미정]", "설명 [미정]")}
    {card("[복지 항목 미정]", "설명 [미정]")}
    {card("[복지 항목 미정]", "설명 [미정]")}
  </div>
  <p class="note" style="margin-top:16px"><b>채용 문의</b> · 담당 부서와 연락처 <span class="tbd">미정</span></p>
</section>
"""
about("careers.html", "채용", "Careers", "새봄대학교병원에서 함께 일할 사람을 찾아요.", career_body, script=FILTER_JS)


# ---------------------------------------------------------------- 메뉴 스크립트 (모든 페이지 공통)
# 위 메뉴(GNB)에 마우스를 올리면 하위 메뉴가 펼쳐지고, ☰ 전체 메뉴와 모바일 '메뉴'는 전체 메뉴를 열어요.
# 아직 없는 페이지("#")는 '준비 중'으로 보여 줘요. 메뉴를 바꿀 땐 위 *_LNB 목록만 고치고 이 스크립트를 다시 돌려요.
import json
SECTIONS = [
    ("진료 안내", "first-visit.html", CARE_LNB),
    ("진료과·센터", "dept.html", DEPT_LNB),
    ("의료진", "doctor.html", DOC_LNB + [("이서하 교수", "doctor.html"), ("윤서준 교수", "doctor-yoon.html"), ("오세린 교수", "doctor-oh.html")]),
    ("보호자 안내", "prepare.html", GUARD_LNB),
    ("아이와 함께", "tour.html", KIDS_LNB),
    ("건강정보", "diseases.html", HEALTH_LNB),
    ("새봄 소개", "greeting.html", ABOUT_LNB),
]
menu_data = [{"t": t, "h": h, "c": [[a, b] for a, b in c]} for t, h, c in SECTIONS]
MENU_JS = """/* 새봄대학교병원 메뉴 (tools/build_sub.py가 만들어요. 직접 고치지 말고 build_sub.py의 메뉴 목록을 고쳐 주세요) */
(function(){
var M=%s;
var css="\\
.mm-drop{position:absolute;left:0;right:0;top:100%%;background:#fff;border-bottom:1px solid var(--line,#e5e7ea);box-shadow:0 10px 24px rgba(0,0,0,.06);display:none}\\
.mm-drop.on{display:block}\\
.mm-drop .in{max-width:var(--max,1240px);margin:0 auto;padding:22px 32px 26px;display:flex;align-items:flex-start;gap:40px}\\
.mm-drop .ttl{font-family:var(--title,inherit);font-size:22px;min-width:150px}\\
.mm-drop ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(150px,auto));gap:10px 32px}\\
.mm-drop a,.mm-full a{color:var(--ink,#1b1d1f);font-size:15px;font-weight:500}\\
.mm-drop a:hover,.mm-full a:hover{color:var(--brand,#2B7470);text-decoration:underline}\\
.mm-soon{color:#a3a8ae;font-size:15px}.mm-soon em{font-style:normal;font-size:11px;margin-left:6px;border:1px solid #d5d8dc;border-radius:99px;padding:1px 6px}\\
.mm-full{position:fixed;inset:0;z-index:200;background:#fff;overflow:auto;display:none}\\
.mm-full.on{display:block}\\
.mm-full .top{display:flex;justify-content:space-between;align-items:center;max-width:var(--max,1240px);margin:0 auto;padding:22px 32px}\\
.mm-full .top b{font-family:var(--title,inherit);font-size:24px;font-weight:400}\\
.mm-full .x{width:42px;height:42px;border-radius:50%%;border:1px solid var(--line,#e5e7ea);background:#fff;font-size:22px;line-height:1;cursor:pointer}\\
.mm-full .grid{max-width:var(--max,1240px);margin:0 auto;padding:8px 32px 60px;display:grid;grid-template-columns:repeat(4,1fr);gap:36px 28px}\\
.mm-full section{padding:0!important;margin:0;background:none}\
.mm-full h3{font-size:17px;font-weight:700;padding-bottom:10px;margin-bottom:10px;border-bottom:2px solid var(--brand-key,#8FCFCB)}\\
.mm-full h3 a{font-size:17px;font-weight:700}\\
.mm-full ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}\\
.lnb .soon{color:#a3a8ae;cursor:default}\\
@media (max-width:900px){.mm-drop{display:none!important}.mm-full .grid{grid-template-columns:1fr 1fr;gap:28px 20px;padding:4px 20px 100px}.mm-full .top{padding:18px 20px}}\\
@media (max-width:560px){.mm-full .grid{grid-template-columns:1fr}}";
var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
function li(c){return '<li>'+(c[1]==='#'?'<span class="mm-soon">'+c[0]+'<em>준비 중</em></span>':'<a href="'+c[1]+'">'+c[0]+'</a>')+'</li>';}
var hd=document.querySelector('header'),gnb=document.querySelector('.gnb');
if(hd&&gnb){
  var dp=document.createElement('div');dp.className='mm-drop';dp.setAttribute('role','region');dp.setAttribute('aria-label','하위 메뉴');hd.appendChild(dp);
  var t;function show(i){clearTimeout(t);var m=M[i];dp.innerHTML='<div class="in"><div class="ttl">'+m.t+'</div><ul>'+m.c.map(li).join('')+'</ul></div>';dp.classList.add('on');}
  function hide(){t=setTimeout(function(){dp.classList.remove('on')},120);}
  [].slice.call(gnb.querySelectorAll('a')).forEach(function(a){
    var i=-1;M.forEach(function(m,k){if(m.t===a.textContent.trim())i=k});if(i<0)return;
    a.setAttribute('aria-haspopup','true');
    a.addEventListener('mouseenter',function(){show(i)});a.addEventListener('focus',function(){show(i)});
  });
  gnb.addEventListener('mouseleave',hide);dp.addEventListener('mouseenter',function(){clearTimeout(t)});dp.addEventListener('mouseleave',hide);
  dp.addEventListener('focusout',function(e){if(!dp.contains(e.relatedTarget)&&!gnb.contains(e.relatedTarget))hide()});
}
var fm=document.createElement('div');fm.className='mm-full';fm.setAttribute('role','dialog');fm.setAttribute('aria-modal','true');fm.setAttribute('aria-label','전체 메뉴');
fm.innerHTML='<div class="top"><b>전체 메뉴</b><button class="x" type="button" aria-label="전체 메뉴 닫기">×</button></div><div class="grid">'+
  M.map(function(m){return '<section><h3><a href="'+m.h+'">'+m.t+'</a></h3><ul>'+m.c.map(li).join('')+'</ul></section>'}).join('')+'</div>';
document.body.appendChild(fm);
var last=null;
function open(e){if(e)e.preventDefault();last=document.activeElement;fm.classList.add('on');document.body.style.overflow='hidden';fm.querySelector('.x').focus();}
function close(){fm.classList.remove('on');document.body.style.overflow='';if(last&&last.focus)last.focus();}
fm.querySelector('.x').addEventListener('click',close);
document.addEventListener('keydown',function(e){if(e.key==='Escape'){if(fm.classList.contains('on'))close();var d=document.querySelector('.mm-drop');if(d)d.classList.remove('on');}});
[].slice.call(document.querySelectorAll('[aria-label="전체 메뉴"]')).forEach(function(b){b.addEventListener('click',open)});
[].slice.call(document.querySelectorAll('.tabbar a')).forEach(function(a){if(a.textContent.trim()==='메뉴')a.addEventListener('click',open)});
})();
""" % json.dumps(menu_data, ensure_ascii=False)
os.makedirs(os.path.join(ROOT, "js"), exist_ok=True)
with open(os.path.join(ROOT, "js", "menu.js"), "w", encoding="utf-8") as f:
    f.write(MENU_JS)
print("wrote js/menu.js")
