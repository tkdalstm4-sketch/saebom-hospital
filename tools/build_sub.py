# 하위 페이지 생성 스크립트 (빌드 없이 배포하기 위해, 결과 HTML을 저장소에 같이 올려요)
# 실행: python3 tools/build_sub.py
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GNB = [("진료 안내", "first-visit.html"), ("진료과·센터", "dept.html"), ("의료진", "doctor.html"),
       ("보호자 안내", "prepare.html"), ("아이와 함께", "tour.html"), ("건강정보", "#"), ("새봄 소개", "#")]

HEAD = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | 새봄대학교병원</title>
<meta name="robots" content="noindex">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&display=swap">
<link rel="stylesheet" href="css/sub.css">
{extra_css}
</head>
<body>
<div class="util"><div class="wrap">
  <div class="util-l"><span>대표전화 <b>[미정]</b></span><a class="er-btn" href="index.html#er">소아응급 24시</a><a href="#">진료협력(의료인)</a></div>
  <div class="util-r"><a href="#">로그인</a><a href="#">내 아이 차트</a><a href="#">글자 크기 +</a><a href="#">EN</a></div>
</div></div>
<header><div class="wrap nav">
  <a class="logo" href="index.html"><span class="mark">로고</span>새봄대학교병원</a>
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
    <div><b>새봄대학교병원</b>새봄대학교 · 온마루 의료재단 <span class="tbd">합류 예정</span><br>주소 [미정]</div>
    <div class="f-call">대표전화<strong>[미정]</strong><span class="er-line">소아응급실 24시간 [미정]</span></div>
  </div>
  <div class="f-links"><a href="#">개인정보 처리방침</a><a href="#">환자 권리와 의무</a><a href="#">웹 접근성</a><a href="#">진료협력</a><a href="#">채용</a><a href="#">후원</a></div>
  <div class="f-group"><span>함께하는 곳</span><span class="slot">온마루 그룹 로고</span><span class="slot">새봄대학교 로고</span><span class="slot">온마루 의료재단</span></div>
</div></footer>
<nav class="tabbar" aria-label="빠른 메뉴">
  <a href="first-visit.html"><i></i>예약</a><a href="doctor.html"><i></i>의료진</a><a class="er-t" href="index.html#er"><i></i>응급</a><a href="#"><i></i>내 아이</a><a href="#"><i></i>메뉴</a>
</nav>
{script}
</body>
</html>
"""


def page(fname, title, active, crumb, en, h1, lead, lnb, lnb_on, body, script="", extra_css=""):
    on = ' class="on"'
    gnb = "".join(f'<a href="{h}"{on if t == active else ""}>{t}</a>' for t, h in GNB)
    crumb_html = "".join(f"<span>{c}</span>" for c in crumb)
    lnb_html = "".join(f'<a href="{h}"{on if t == lnb_on else ""}>{t}</a>' for t, h in lnb)
    html = HEAD.format(title=title, extra_css=extra_css, gnb=gnb, crumb=crumb_html, en=en, h1=h1,
                       lead=lead, lnb=lnb_html) + body + FOOT.format(script=script)
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", fname)


# ---------------------------------------------------------------- 1. 진료과
DEPT_LNB = [("소아청소년과", "#"), ("소아외과계", "#"), ("소아청소년정신과", "dept.html"), ("진료지원과", "#"),
            ("전문센터", "#"), ("질환·증상으로 찾기", "#")]

def doc_card(name, role, sp, days, link="doctor.html"):
    d = "".join(f"<span>{x}</span>" for x in days)
    return f"""<article class="doc"><div class="ph"><span>교수 사진</span></div><div class="b"><small>{role}</small><h3>{name}</h3><p>{sp}</p><div class="days">{d}</div><div class="btns"><a class="pri" href="{link}">자세히 보기</a><a href="#">진료예약</a></div></div></article>"""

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
    <div class="ph" style="height:300px;border-radius:var(--r)"><span>진료실 · 상담실 사진</span></div>
  </div>
</section>

<!-- ② 이런 아이가 와요 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">② 주요 질환</span><h2>이런 아이가 와요</h2><p>누르면 질환 설명과 이 질환을 보는 의료진으로 이어져요.</p></div></div>
  <div class="chips"><a href="#">ADHD</a><a href="#">틱 장애</a><a href="#">불안</a><a href="#">우울</a><a href="#">자폐 스펙트럼</a><a href="#">학교 적응 어려움</a><a href="#">수면 문제</a><a href="#">분노 조절</a></div>
</section>

<!-- ③ 의료진 -->
<section class="blk" id="docs">
  <div class="blk-h"><div><span class="no">③ 의료진</span><h2>소아청소년정신과 의료진</h2></div><a class="more" href="doctor.html">전체 보기 →</a></div>
  <div class="grid3">
    {doc_card("이서하 교수", "병원장 · 소아청소년정신과", "불안 · 우울 · ADHD", ["월 오전", "수 오후"])}
    {doc_card("[의료진 이름] 교수", "소아청소년정신과", "[전문분야]", ["화 오전", "목 오후"], "#")}
    {doc_card("[의료진 이름] 교수", "소아청소년정신과", "[전문분야]", ["수 오전", "금 오전"], "#")}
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
    <div class="ph" style="height:240px;border-radius:var(--r)"><span>층별 안내도</span></div>
    <div><p style="font-size:18px;font-weight:700">[건물 · 층 미정]</p><p style="margin-top:6px;color:var(--sub)">접수 후 대기실에서 아이 이름으로 불러 드려요.</p></div>
  </div>
</section>
"""
page("dept.html", "소아청소년정신과", "진료과·센터", ["진료과·센터", "소아청소년정신과"], "Child &amp; Adolescent Psychiatry",
     "소아청소년정신과", "진료과 페이지 뼈대예요. 다른 분과도 같은 틀로 만들어요.", DEPT_LNB, "소아청소년정신과", dept_body)

# ---------------------------------------------------------------- 2. 의료진 프로필
DOC_LNB = [("의료진 찾기", "#"), ("진료과별 의료진", "#"), ("진료시간표", "#"), ("칭찬합니다", "#")]
doc_body = """
<!-- ① 기본 정보 -->
<section class="blk">
  <div style="display:grid;grid-template-columns:340px 1fr;gap:48px;align-items:start" class="doc-top">
    <div class="ph" style="height:420px;border-radius:var(--r)"><span>교수 사진 (가능하면 짧은 영상)</span></div>
    <div>
      <span class="no">① 기본 정보</span>
      <p style="font-size:14px;color:var(--sub)">소아청소년정신과 · 마음건강센터</p>
      <h2 style="font-size:36px;font-weight:800;letter-spacing:-.03em;margin-top:4px">이서하 <span style="font-size:20px;font-weight:600;color:var(--sub)">교수 · 병원장</span></h2>
      <p class="calm" style="margin-top:22px">아이와의 진료 약속 — "아이가 하고 싶은 말을 먼저 듣습니다"</p>
      <div class="btns" style="margin-top:26px"><a class="btn pri" href="#">진료예약</a><a class="btn" href="#sched">진료시간 보기</a><a class="btn" href="#">칭찬하기</a></div>
      <div class="note" style="margin-top:22px"><b>대상 연령</b> · 영유아 · 학령기 · 청소년 <span class="tbd">확인 필요</span></div>
    </div>
  </div>
</section>

<!-- ② 외래 시간표 -->
<section class="blk" id="sched">
  <div class="blk-h"><div><span class="no">② 외래 시간표</span><h2>진료 시간</h2></div></div>
  <div class="sched-wrap"><table class="sched">
    <thead><tr><th></th><th>월</th><th>화</th><th>수</th><th>목</th><th>금</th><th>토</th></tr></thead>
    <tbody>
      <tr><td class="d">오전</td><td><i class="o"></i></td><td class="x">–</td><td class="x">–</td><td class="x">–</td><td class="x">–</td><td class="x">–</td></tr>
      <tr><td class="d">오후</td><td class="x">–</td><td class="x">–</td><td><i class="o"></i></td><td class="x">–</td><td class="x">–</td><td class="x">–</td></tr>
    </tbody>
  </table></div>
</section>

<!-- ③ 전문분야 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 전문분야 · 진료 질환</span><h2>이런 진료를 해요</h2><p>누르면 질환 설명으로 이어져요.</p></div></div>
  <div class="chips"><a href="#">불안</a><a href="#">우울</a><a href="#">ADHD</a><a href="#">학교 적응 어려움</a><a href="#">몸이 아픈 아이의 마음 돌봄</a></div>
</section>

<!-- ④~⑥ 학력 · 경력 · 연구 -->
<section class="blk">
  <div class="grid3">
    <div><span class="no">④ 학력</span><h3 style="font-size:19px;font-weight:700;margin-bottom:12px">학력</h3><ul style="font-size:15px;color:var(--sub);display:grid;gap:6px"><li>[학력 미정]</li><li>[학력 미정]</li></ul></div>
    <div><span class="no">⑤ 경력</span><h3 style="font-size:19px;font-weight:700;margin-bottom:12px">경력</h3><ul style="font-size:15px;color:var(--sub);display:grid;gap:6px"><li>새봄대학교병원 병원장</li><li>[경력 미정]</li></ul></div>
    <div><span class="no">⑥ 연구 · 학회</span><h3 style="font-size:19px;font-weight:700;margin-bottom:12px">연구 · 학회</h3><ul style="font-size:15px;color:var(--sub);display:grid;gap:6px"><li>[논문 제목 자리]</li><li>[학회 활동 자리]</li></ul></div>
  </div>
</section>

<!-- ⑦ 방송 · 칼럼 -->
<section class="blk">
  <div class="blk-h"><div><span class="no">⑦ 방송 · 칼럼</span><h2>이서하 교수의 글</h2></div></div>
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
doc_css = "<style>@media (max-width:900px){.doc-top{grid-template-columns:1fr!important}.doc-top .ph{height:300px!important}}</style>"
page("doctor.html", "이서하 교수", "의료진", ["의료진", "의료진 찾기", "이서하 교수"], "Medical Specialist",
     "이서하 교수", "의료진 프로필 뼈대예요. 모든 교수 페이지가 같은 순서로 보여요.", DOC_LNB, "의료진 찾기", doc_body, extra_css=doc_css)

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
      <p style="margin-top:8px;color:var(--sub)" id="talkWhen">[나이별 안내 자리] 이 나이는 하루 전에 짧고 쉽게 이야기해 주세요.</p>
      <h3 style="font-size:19px;font-weight:700;margin-top:28px">준비물 체크리스트</h3>
      <div class="check" style="margin-top:12px">
        <label><input type="checkbox">건강보험 정보 · 이전 진료 기록</label>
        <label><input type="checkbox">먹고 있는 약 (이름 사진도 괜찮아요)</label>
        <label><input type="checkbox">아이가 좋아하는 장난감이나 책 하나</label>
        <label><input type="checkbox">간식 · 물 <span class="tbd" id="fastTag">금식 여부 확인</span></label>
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
      <div class="ph" style="height:320px;border-radius:var(--r)"><span>그림책 · 영상 자리<br>(캐릭터 미정)</span></div>
      <div>
        <p class="calm">병원에 가는 건 벌이 아니에요.</p>
        <p style="margin-top:16px;font-size:18px;line-height:1.8" id="kidText">[아이에게 읽어 주는 쉬운 문장 자리]<br>오늘은 의사 선생님을 만나요.<br>선생님은 몸이 어떤지 물어보고, 살펴봐요.</p>
        <div class="btns" style="margin-top:20px"><a class="btn" href="tour.html">사진으로 미리 보기</a><a class="btn" href="books.html">그림책 · 영상 보기</a></div>
      </div>
    </div>
  </div>

  <div data-pane="s" hidden style="margin-top:28px">
    <p style="font-size:17px">형제자매도 걱정하고 있어요. 아픈 아이가 왜 병원에 가는지, 언제 돌아오는지 짧게 알려 주세요.</p>
    <div class="ph" style="height:200px;border-radius:var(--r);margin-top:20px"><span>형제자매용 그림 자리</span></div>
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
    document.getElementById('talkWhen').textContent='[나이별 안내 자리] '+talk[age];
    document.getElementById('kidText').innerHTML='[아이에게 읽어 주는 쉬운 문장 자리]<br>'+kid[type];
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
  <div class="ph" style="height:200px;border-radius:var(--r)"><span>도착 → 접수 → 진료 → 검사 → 수납 → 약국 흐름 그림</span></div>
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
    return f"""<article class="stop" data-r="{routes}"><div class="ph"><span>{ph}</span></div><div class="b"><small>{no}</small><h3>{name}</h3><p>{kid}</p></div></article>"""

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
  <div class="ph" style="height:420px;border-radius:var(--r)"><span>360도 가상 투어 화면 자리<br>(촬영 범위 <b>[미정]</b>)</span></div>
</section>

<!-- ④ 같이 읽기 / 보호자용 -->
<section class="blk">
  <span class="no">④ 보기 전에</span>
  <div class="seg" role="tablist" style="margin-top:6px">
    <button role="tab" aria-selected="true" data-tab="k">아이와 함께 읽기</button>
    <button role="tab" aria-selected="false" data-tab="g">보호자용</button>
  </div>
  <div data-pane="k" style="margin-top:28px" class="grid2">
    <div class="ph" style="height:260px;border-radius:var(--r)"><span>안내 캐릭터 자리<br>(캐릭터 미정)</span></div>
    <div>
      <p class="calm">병원은 아픈 곳을 낫게 해 주는 곳이에요.</p>
      <p style="margin-top:16px;font-size:18px;line-height:1.8">[아이에게 읽어 주는 쉬운 문장 자리]<br>사진을 보면서 어디가 제일 궁금한지 골라 봐요.<br>궁금한 건 선생님에게 물어봐도 돼요.</p>
    </div>
  </div>
  <div data-pane="g" hidden style="margin-top:28px" class="grid2">
    <div>
      <h3 style="font-size:19px;font-weight:700">언제 같이 보면 좋을까요</h3>
      <p style="margin-top:8px;color:var(--sub)">방문 하루이틀 전에 같이 보면 좋아요. 아이가 무서워하는 장소는 건너뛰어도 괜찮아요.</p>
      <h3 style="font-size:19px;font-weight:700;margin-top:28px">함께 보면 좋은 페이지</h3>
      <div class="btns" style="margin-top:12px"><a class="btn" href="prepare.html">진료 준비 가이드</a><a class="btn" href="books.html">그림책 · 영상</a></div>
    </div>
    <div class="note"><b>직접 둘러보기</b> · 입원이나 수술 전에 병원을 미리 와서 보는 방문 프로그램 <span class="tbd">운영 여부 미정</span></div>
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
})();
</script>""" + TAB_JS
page("tour.html", "병원 미리 보기", "아이와 함께", ["아이와 함께", "병원 미리 보기"], "Hospital Preview",
     "병원 미리 보기", "아이와 함께 사진과 가상 투어로 병원을 먼저 둘러봐요.", KIDS_LNB, "병원 미리 보기", tour_body, script=tour_js)

# ---------------------------------------------------------------- 6. 그림책 · 영상
def book(topic, age, title, fmt, mins):
    f = "".join(f"<span>{x}</span>" for x in fmt)
    return f"""<article class="book" data-t="{topic}"><div class="ph"><span>표지 자리</span></div><div class="b"><small>{age}</small><h3>{title} <span class="tbd">가제</span></h3><div class="days">{f}<span>{mins}</span></div><div class="btns"><a class="pri" href="#">같이 보기</a><a href="#">보호자 안내</a></div></div></article>"""

books_body = f"""
<!-- ① 이번 주 함께 읽어요 -->
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div class="ph" style="height:320px;border-radius:var(--r)"><span>대표 그림책 펼친 면<br>(캐릭터 미정)</span></div>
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
    <div class="card"><div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"><span>색칠 그림</span></div><b>색칠 놀이</b><p style="font-size:14px;color:var(--sub);margin-top:6px">인쇄해서 색칠해요.</p></div>
    <div class="card"><div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"><span>용기 스티커</span></div><b>용기 스티커판</b><p style="font-size:14px;color:var(--sub);margin-top:6px">하나 해낼 때마다 붙여요.</p></div>
    <div class="card"><div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"><span>병원 놀이 종이 인형</span></div><b>종이 인형</b><p style="font-size:14px;color:var(--sub);margin-top:6px">의사, 간호사, 나</p></div>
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
    <div class="ph" style="height:300px;border-radius:var(--r)"><span>10대 라운지 사진<br>(아이 캐릭터 대신 실사 · 톤 미정)</span></div>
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
    <div class="card"><div class="ph" style="height:120px;border-radius:12px;margin-bottom:14px"><span>라운지</span></div><b>10대 라운지</b><p style="font-size:14px;color:var(--sub);margin-top:6px">[층 · 운영 시간 미정]</p></div>
    <div class="card"><div class="ph" style="height:120px;border-radius:12px;margin-bottom:14px"><span>공부 공간</span></div><b>공부 · 시험 준비</b><p style="font-size:14px;color:var(--sub);margin-top:6px"><a href="school.html" style="text-decoration:underline">병원학교</a>와 이어져요.</p></div>
    <div class="card"><div class="ph" style="height:120px;border-radius:12px;margin-bottom:14px"><span>친구</span></div><b>친구 연락 · 면회</b><p style="font-size:14px;color:var(--sub);margin-top:6px">면회 규칙 [미정]</p></div>
    <div class="card"><div class="ph" style="height:120px;border-radius:12px;margin-bottom:14px"><span>프로그램</span></div><b>또래 프로그램</b><p style="font-size:14px;color:var(--sub);margin-top:6px">[프로그램 이름 미정]</p></div>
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
    <div class="ph" style="height:300px;border-radius:var(--r)"><span>병원학교 교실 사진</span></div>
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
    <div class="ph" style="height:240px;border-radius:var(--r)"><span>병원학교 그림 자리<br>(캐릭터 미정)</span></div>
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
    <div class="card"><div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"><span>교실 사진</span></div><b>교실 수업</b><p style="font-size:14px;color:var(--sub);margin-top:6px">걸어서 올 수 있는 날, 병원학교 교실에서</p></div>
    <div class="card"><div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"><span>병실 수업 사진</span></div><b>병실 찾아가는 수업</b><p style="font-size:14px;color:var(--sub);margin-top:6px">침대를 벗어나기 어려운 날</p></div>
    <div class="card"><div class="ph" style="height:140px;border-radius:12px;margin-bottom:14px"><span>원격 수업 사진</span></div><b>원격 수업</b><p style="font-size:14px;color:var(--sub);margin-top:6px">감염 관리가 필요하거나 집에서 통원할 때</p></div>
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
