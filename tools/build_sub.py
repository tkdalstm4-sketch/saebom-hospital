# 하위 페이지 생성 스크립트 (빌드 없이 배포하기 위해, 결과 HTML을 저장소에 같이 올려요)
# 실행: python3 tools/build_sub.py
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GNB = [("진료 안내", "first-visit.html"), ("진료과·센터", "dept.html"), ("의료진", "doctor.html"),
       ("보호자 안내", "prepare.html"), ("아이와 함께", "#"), ("건강정보", "#"), ("새봄 소개", "#")]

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
    <a class="card" href="#"><b>병원학교</b><p style="font-size:14px;color:var(--sub);margin-top:6px">입원 중 학습과 학교 연계</p></a>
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
        <div class="btns" style="margin-top:20px"><a class="btn" href="#">사진으로 미리 보기</a><a class="btn" href="#">영상 보기</a></div>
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
