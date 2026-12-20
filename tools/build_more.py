# 새봄대학교병원 추가 페이지 생성 스크립트
# build_sub.py는 예전 틀이라 더 쓰지 않아요. 이 스크립트는 first-visit.html의 머리말·꼬리말을 그대로 빌려서
# 새 페이지(예약, 시간표, 진료과 목록, 의료진 목록 등)를 만들어요.  실행: python3 tools/build_more.py
import os, re, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from site_data import *

TPL = open(os.path.join(ROOT, "first-visit.html"), encoding="utf-8").read()
MAIN_OPEN = '<main class="page"><div class="wrap">'
HEAD_T, rest = TPL.split(MAIN_OPEN, 1)
FOOT_T = "</div></main>" + rest.split("</div></main>", 1)[1]
FOOT_T = re.sub(r"\n<script>.*?</script>\s*(?=</body>)", "\n", FOOT_T, flags=re.S)

def gnb_html(active):
    return "".join(f'<a href="{h}"{" class=\"on\"" if t == active else ""}>{t}</a>' for t, h in GNB)

def lnb_html(lnb, on):
    return "".join(f'<a href="{h}"{" class=\"on\"" if t == on else ""}>{t}</a>' for t, h in lnb)

def make(fname, title, active, crumb, en, h1, lead, lnb, lnb_on, body, script="", extra_css=""):
    sec = dict(GNB)
    ch = "".join((f'<a href="{sec[c]}">{c}</a>' if i == 0 and c in sec else f"<span>{c}</span>") for i, c in enumerate(crumb))
    h = HEAD_T
    h = re.sub(r"<title>.*?</title>", f"<title>{title} | 새봄대학교병원</title>", h, flags=re.S)
    h = re.sub(r'<nav class="gnb"[^>]*>.*?</nav>', lambda m: f'<nav class="gnb" aria-label="주요 메뉴">{gnb_html(active)}</nav>', h, flags=re.S)
    h = re.sub(r'<nav class="crumb"[^>]*>.*?</nav>', lambda m: f'<nav class="crumb" aria-label="현재 위치"><a href="index.html">홈</a>{ch}</nav>', h, flags=re.S)
    h = re.sub(r'<div class="en">.*?</div>', lambda m: f'<div class="en">{en}</div>', h, count=1, flags=re.S)
    h = re.sub(r"<h1>.*?</h1>", lambda m: f"<h1>{h1}</h1>", h, count=1, flags=re.S)
    h = re.sub(r'<p class="lead">.*?</p>', lambda m: f'<p class="lead">{lead}</p>', h, count=1, flags=re.S)
    h = re.sub(r'<nav class="lnb"[^>]*>.*?</nav>', lambda m: f'<nav class="lnb" aria-label="하위 메뉴">{lnb_html(lnb, lnb_on)}</nav>', h, flags=re.S)
    if extra_css:
        h = h.replace("</head>", extra_css + "\n</head>")
    f = FOOT_T.replace("</body>", (script + "\n" if script else "") + "</body>")
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as fh:
        fh.write(h + MAIN_OPEN + body + f)
    print("wrote", fname)

def blk(no, title, inner, sub="", more=""):
    s = f"<p>{sub}</p>" if sub else ""
    return f'<section class="blk"><div class="blk-h"><div><span class="no">{no}</span><h2>{title}</h2>{s}</div>{more}</div>{inner}</section>'

def card(t, d, href=None, small=None):
    tag = "a" if href else "div"
    hr = f' href="{href}"' if href else ""
    sm = f'<small style="color:var(--sub)">{small}</small>' if small else ""
    return f'<{tag} class="card"{hr}>{sm}<b style="display:block;margin-top:4px">{t}</b><p style="font-size:14px;color:var(--sub);margin-top:6px">{d}</p></{tag}>'

def faq(items):
    return '<div class="acc">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"

def ph(h=260):
    return f'<div class="ph" style="height:{h}px;border-radius:var(--r)"></div>'

# ------------------------------------------------------------------ 의료진
def ini(en):
    return "".join(w[0] for w in en.split())

DOC_BY_FILE = {d[0]: d for d in DOCTORS}
GROUP_NAME = dict(GROUPS)

def doc_card(d):
    f, nm, en, dept, grp, role, center, say, chips, days, edu, car, img = d
    pic = (f'<img class="doc-pic" src="images/photos/{img}.webp" alt="{nm} {role.split(" ")[0]}" loading="lazy">' if img
           else f'<div class="doc-pic mono" aria-hidden="true">{ini(en)}</div>')
    dd = "".join(f"<span>{x}</span>" for x in days)
    return (f'<article class="doc" data-g="{grp}" data-n="{nm} {en} {dept} {center} {" ".join(chips)}">{pic}'
            f'<div class="b"><small>{dept}</small><h3>{nm} {role.split(" ")[0]}</h3><p>{center}</p><div class="days">{dd}</div>'
            f'<div class="btns"><a class="pri" href="{f}">자세히 보기</a><a href="reserve.html?doc={nm}">진료예약</a></div></div></article>')

SCHED_COLS = ["월", "화", "수", "목", "금", "토"]
def sched_rows(days):
    out = []
    for ap in ("오전", "오후"):
        cells = "".join('<td><i class="o"></i></td>' if f"{d} {ap}" in days else '<td class="x">–</td>' for d in SCHED_COLS)
        out.append(f'<tr><td class="d">{ap}</td>{cells}</tr>')
    return "".join(out)

def profile_body(d):
    f, nm, en, dept, grp, role, center, say, chips, days, edu, car, img = d
    r = role.split(" ")[0]
    pic = (f'<img class="doc-top-pic" src="images/photos/{img}.webp" alt="{nm} {r}" style="width:100%;height:420px;object-fit:cover;object-position:50% 0;border-radius:var(--r);background:var(--brand-soft)">' if img
           else f'<div class="doc-top-pic mono big" aria-hidden="true">{ini(en)}</div>')
    chip_html = "".join(f'<a href="diseases.html">{c}</a>' for c in chips)
    paper = f"{dept} 분야 임상 연구 · 국내외 학회 발표"
    return f"""
<section class="blk">
  <div style="display:grid;grid-template-columns:340px 1fr;gap:48px;align-items:start" class="doc-top">
    {pic}
    <div>
      <p style="font-size:14px;color:var(--sub)">{dept} · {center}</p>
      <h2 style="font-size:36px;font-weight:800;letter-spacing:-.03em;margin-top:4px">{nm} <span style="font-size:20px;font-weight:600;color:var(--sub)">{role}</span></h2>
      <p class="calm" style="margin-top:22px">아이와의 진료 약속 — "{say}"</p>
      <div class="btns" style="margin-top:26px"><a class="btn pri" href="reserve.html?doc={nm}">진료예약</a><a class="btn" href="#sched">진료시간 보기</a><a class="btn" href="praise.html">칭찬하기</a></div>
      <div class="note" style="margin-top:22px"><b>대상 연령</b> · 신생아부터 만 18세까지</div>
    </div>
  </div>
</section>
<section class="blk" id="sched">
  <div class="blk-h"><div><span class="no">외래 시간표</span><h2>진료 시간</h2><p>휴진은 공지로 알려 드려요.</p></div><a class="more" href="schedule.html">전체 시간표 →</a></div>
  <div class="sched-wrap"><table class="sched"><thead><tr><th></th><th>월</th><th>화</th><th>수</th><th>목</th><th>금</th><th>토</th></tr></thead><tbody>{sched_rows(days)}</tbody></table></div>
</section>
<section class="blk">
  <div class="blk-h"><div><span class="no">전문분야 · 진료 질환</span><h2>이런 진료를 해요</h2><p>누르면 질환 설명으로 이어져요.</p></div></div>
  <div class="chips">{chip_html}</div>
</section>
<section class="blk">
  <div class="grid3">
    <div><span class="no">학력</span><h3 style="font-size:19px;font-weight:700;margin-bottom:12px">학력</h3><ul style="font-size:15px;color:var(--sub);display:grid;gap:6px">{"".join(f"<li>{x}</li>" for x in edu)}</ul></div>
    <div><span class="no">경력</span><h3 style="font-size:19px;font-weight:700;margin-bottom:12px">경력</h3><ul style="font-size:15px;color:var(--sub);display:grid;gap:6px">{"".join(f"<li>{x}</li>" for x in car)}</ul></div>
    <div><span class="no">연구 · 학회</span><h3 style="font-size:19px;font-weight:700;margin-bottom:12px">연구 · 학회</h3><ul style="font-size:15px;color:var(--sub);display:grid;gap:6px"><li>{paper}</li><li>새봄 소아의학 심포지엄 연자</li></ul></div>
  </div>
</section>
<section class="blk">
  <div class="blk-h"><div><span class="no">칭찬합니다</span><h2>보호자가 남긴 이야기</h2></div><a class="more" href="praise.html">칭찬 남기기 →</a></div>
  <div class="grid2">
    <div class="card"><p>아이가 병원을 무서워했는데, 눈높이를 맞춰 천천히 설명해 주셔서 진료실에서 웃고 나왔어요.</p><small style="color:var(--faint)">보호자 · 2026.11</small></div>
    <div class="card"><p>검사 결과를 그림으로 그려 가며 설명해 주셔서 저도 아이도 이해할 수 있었어요.</p><small style="color:var(--faint)">보호자 · 2026.12</small></div>
  </div>
</section>
"""

DOC_CSS = "<style>@media (max-width:900px){.doc-top{grid-template-columns:1fr!important}.doc-top .doc-top-pic{height:340px!important}}</style>"

for d in DOCTORS:
    if d[2] and d[0] in ("doctor.html", "doctor-yoon.html", "doctor-oh.html"):
        continue  # 이미 만든 세 분 프로필은 그대로 둬요
    f, nm, en, dept, grp, role, center = d[:7]
    make(f, f"{nm} {role.split(' ')[0]}", "의료진", ["의료진", "의료진 찾기", f"{nm} {role.split(' ')[0]}"], "Medical Specialist",
         f"{nm} {role.split(' ')[0]}", f"{dept} · {center}", DOC_LNB, "의료진 찾기", profile_body(d), extra_css=DOC_CSS)

# 의료진 찾기
FIND_JS = """<script>
(function(){
var q=document.getElementById('dq'),cards=[].slice.call(document.querySelectorAll('#dl .doc')),emp=document.getElementById('de'),g='all';
function run(){var v=q.value.trim().toLowerCase(),n=0;cards.forEach(function(c){var ok=(g==='all'||c.dataset.g===g)&&(!v||c.dataset.n.toLowerCase().indexOf(v)>-1);c.hidden=!ok;if(ok)n++});emp.hidden=n>0;document.getElementById('dc').textContent=n}
q.addEventListener('input',run);
[].slice.call(document.querySelectorAll('[data-gf]')).forEach(function(b){b.addEventListener('click',function(){g=b.dataset.gf;[].slice.call(document.querySelectorAll('[data-gf]')).forEach(function(x){x.setAttribute('aria-pressed',x===b)});run()})});
var m=location.search.match(/dept=(\\w+)/);if(m){var b=document.querySelector('[data-gf="'+m[1]+'"]');if(b)b.click()}
})();
</script>"""
gbtn = '<button type="button" data-gf="all" aria-pressed="true">전체</button>' + "".join(f'<button type="button" data-gf="{k}" aria-pressed="false">{v}</button>' for k, v in GROUPS if any(d[4] == k for d in DOCTORS))
find_body = f"""
<section class="blk">
  <div class="sch"><input id="dq" type="search" placeholder="이름, 진료과, 질환으로 찾아보세요" aria-label="의료진 검색"></div>
  <div class="chips filt" style="margin-top:16px">{gbtn}</div>
  <p style="margin-top:18px;font-size:14px;color:var(--sub)">대표 의료진 <b id="dc" style="color:var(--ink)">{len(DOCTORS)}</b>명</p>
</section>
<section class="blk" style="padding-top:0;border-top:0">
  <div class="grid3" id="dl">{"".join(doc_card(d) for d in DOCTORS)}</div>
  <p id="de" hidden style="padding:48px 0;text-align:center;color:var(--sub)">찾는 의료진이 없어요. 대표전화 1500-0000으로 문의해 주세요.</p>
</section>
"""
make("doctor-find.html", "의료진 찾기", "의료진", ["의료진", "의료진 찾기"], "Find a Doctor", "의료진 찾기",
     "이름이나 진료과로 찾고, 바로 진료예약으로 이어져요.", DOC_LNB, "의료진 찾기", find_body, script=FIND_JS)

# 진료과별 의료진
DEPT_ORDER = []
for d in DOCTORS:
    if d[3] not in DEPT_ORDER:
        DEPT_ORDER.append(d[3])
dd_html = ""
for k, v in GROUPS:
    items = [d for d in DOCTORS if d[4] == k]
    if not items:
        continue
    rows = "".join(
        f'<a class="card" href="{d[0]}" style="display:flex;gap:14px;align-items:center">'
        + (f'<img src="images/photos/{d[12]}.webp" alt="" width="56" height="56" style="width:56px;height:56px;border-radius:50%;object-fit:cover;object-position:50% 8%">' if d[12]
           else f'<span class="mono sm" aria-hidden="true">{ini(d[2])}</span>')
        + f'<span><small style="color:var(--sub)">{d[3]}</small><b style="display:block">{d[1]} {d[5].split(" ")[0]}</b></span></a>' for d in items)
    dd_html += blk("", v, f'<div class="grid3">{rows}</div>', more=f'<a class="more" href="doctor-find.html?dept={k}">이 분야 의료진 카드로 보기 →</a>')
make("doctor-dept.html", "진료과별 의료진", "의료진", ["의료진", "진료과별 의료진"], "Doctors by Department", "진료과별 의료진",
     "진료과를 먼저 고르고 의료진을 찾아보세요.", DOC_LNB, "진료과별 의료진", dd_html)

# 진료시간표
SCH_JS = """<script>
(function(){var g='all',rows=[].slice.call(document.querySelectorAll('#st tbody tr'));
[].slice.call(document.querySelectorAll('[data-gf]')).forEach(function(b){b.addEventListener('click',function(){g=b.dataset.gf;[].slice.call(document.querySelectorAll('[data-gf]')).forEach(function(x){x.setAttribute('aria-pressed',x===b)});rows.forEach(function(r){r.hidden=!(g==='all'||r.dataset.g===g)})})});})();
</script>"""
srows = ""
for d in DOCTORS:
    cells = ""
    for day in SCHED_COLS:
        am, pm = f"{day} 오전" in d[9], f"{day} 오후" in d[9]
        t = "종일" if am and pm else "오전" if am else "오후" if pm else "–"
        cells += f'<td class="{"" if t != "–" else "x"}">{t}</td>'
    srows += f'<tr data-g="{d[4]}"><td class="d"><a href="{d[0]}" style="text-decoration:underline">{d[1]} {d[5].split(" ")[0]}</a></td><td style="text-align:left;white-space:nowrap">{d[3]}</td>{cells}</tr>'
sched_body = f"""
<section class="blk">
  <div class="blk-h"><div><span class="no">외래 진료시간표</span><h2>의료진별 진료시간표</h2><p>외래 진료는 오전 8시 30분 ~ 오후 5시 30분(점심 12:30 ~ 1:30)이에요. 토요일은 오전만 진료해요.</p></div></div>
  <div class="chips filt" style="margin-bottom:20px">{gbtn}</div>
  <div class="sched-wrap"><table class="sched" id="st"><thead><tr><th>의료진</th><th>분과</th><th>월</th><th>화</th><th>수</th><th>목</th><th>금</th><th>토</th></tr></thead><tbody>{srows}</tbody></table></div>
  <div class="note" style="margin-top:20px"><b>알려 드려요</b> · 학회, 수술, 연수로 진료가 바뀔 때는 <a href="news.html" style="text-decoration:underline">소식 · 공지</a>와 진료예약 문자로 먼저 알려 드려요.</div>
</section>
<section class="blk">
  <div class="grid3">
    {card("소아응급실", "365일 24시간, 예약 없이 바로 오세요.", "er.html")}
    {card("진료예약", "전화, 홈페이지, 방문으로 예약해요.", "reserve.html")}
    {card("진료비 · 서류", "진단서와 영수증 발급을 안내해요.", "fees.html")}
  </div>
</section>
"""
make("schedule.html", "진료시간표", "진료 안내", ["진료 안내", "진료시간표"], "Outpatient Schedule", "진료시간표",
     "의료진별로 오전·오후 진료를 한눈에 봐요.", CARE_LNB, "진료시간표", sched_body, script=SCH_JS)

# ------------------------------------------------------------------ 진료예약
RES_JS = """<script>
(function(){
var f=document.getElementById('rf'),ok=document.getElementById('rok');
var m=location.search.match(/doc=([^&]+)/);if(m){var s=document.getElementById('rdoc');try{s.value=decodeURIComponent(m[1])}catch(e){}}
var h=location.hash==='#consult';if(h){document.getElementById('rtype').value='첫방문 상담'}
f.addEventListener('submit',function(e){e.preventDefault();ok.hidden=false;f.hidden=true;ok.scrollIntoView({behavior:'smooth',block:'center'})});
document.getElementById('rback').addEventListener('click',function(){ok.hidden=true;f.hidden=false;f.reset()});
})();
</script>"""
docopts = '<option value="">의료진을 정하지 않았어요</option>' + "".join(f'<option>{d[1]} {d[5].split(" ")[0]}</option>' for d in DOCTORS)
deptopts = "".join(f"<option>{x}</option>" for x in DEPT_ORDER)
res_body = f"""
<section class="blk">
  <div class="blk-h"><div><span class="no">예약 방법</span><h2>예약은 세 가지 방법이 있어요</h2></div></div>
  <div class="grid3">
    {card("전화 예약", "평일 오전 8시 30분 ~ 오후 5시 30분 · 상담 간호사가 받아요.", "tel:15000000", "대표전화")}
    {card("온라인 예약", "아래 신청서를 보내면 상담 간호사가 전화로 일정을 확정해 드려요.", "#form", "홈페이지")}
    {card("방문 예약", "본관 1층 원무창구에서 다음 진료를 바로 예약할 수 있어요.", "directions.html", "방문")}
  </div>
</section>
<section class="blk" id="form"><span id="consult"></span>
  <div class="blk-h"><div><span class="no">온라인 예약 신청</span><h2>예약 신청서</h2><p>신청 후 영업일 1일 안에 상담 간호사가 연락드려요. 응급 상황이면 신청하지 말고 바로 119나 소아응급실로 와 주세요.</p></div></div>
  <form id="rf" class="fform">
    <label>진료 유형<select id="rtype" required><option>일반 진료</option><option>첫방문 상담</option><option>재진 · 검사 예약</option></select></label>
    <label>진료과<select required>{deptopts}</select></label>
    <label>의료진<select id="rdoc">{docopts}</select></label>
    <label>희망 날짜<input type="date" required></label>
    <label>아이 이름<input type="text" placeholder="이름" required></label>
    <label>아이 나이<input type="text" placeholder="예: 만 5세" required></label>
    <label>보호자 연락처<input type="tel" placeholder="010-0000-0000" required></label>
    <label class="full">진료받고 싶은 이유<textarea rows="3" placeholder="아이의 증상이나 걱정을 적어 주세요"></textarea></label>
    <label class="full chk"><input type="checkbox" required> 예약 상담을 위한 개인정보 수집 · 이용에 동의해요. (<a href="privacy.html" style="text-decoration:underline">내용 보기</a>)</label>
    <div class="full"><button class="btn pri" type="submit">예약 신청하기</button></div>
  </form>
  <div id="rok" hidden class="card" style="text-align:center;padding:48px 24px">
    <h3 style="font-size:24px;font-weight:800">신청이 접수됐어요</h3>
    <p style="margin-top:10px;color:var(--sub)">영업일 1일 안에 상담 간호사가 적어 주신 번호로 전화드릴게요.<br>급한 일이면 대표전화 1500-0000으로 바로 연락해 주세요.</p>
    <div class="btns" style="justify-content:center;margin-top:22px"><button class="btn" id="rback" type="button">다시 작성하기</button><a class="btn pri" href="first-visit.html">처음 오셨나요 보기</a></div>
  </div>
</section>
<section class="blk">
  <div class="blk-h"><div><span class="no">예약 전에 알아 두세요</span><h2>자주 묻는 예약 질문</h2></div></div>
  {faq([("예약 없이 가도 되나요?", "외래는 예약하고 오시는 걸 권해요. 열이 심하거나 다친 경우처럼 급할 때는 예약 없이 소아응급실로 오세요."),
        ("예약을 바꾸거나 취소하고 싶어요.", "진료 하루 전까지 대표전화로 알려 주시면 바꿀 수 있어요. 다음 날 예약은 오전 중에 알려 주세요."),
        ("첫 방문인데 어느 과로 예약해야 할지 모르겠어요.", "‘첫방문 상담’을 골라 주세요. 상담 간호사가 아이 증상을 듣고 맞는 진료과를 안내해 드려요."),
        ("다른 병원 진료의뢰서가 꼭 필요한가요?", "필수는 아니에요. 다만 검사 결과나 처방 기록을 가져오시면 진료가 훨씬 빨라져요.")])}
</section>
"""
make("reserve.html", "진료예약", "진료 안내", ["진료 안내", "진료예약"], "Reservation", "진료예약",
     "전화, 온라인, 방문으로 예약해요.", CARE_LNB, "진료예약", res_body, script=RES_JS)

# ------------------------------------------------------------------ 소아응급실
er_body = f"""
<section class="blk">
  <div class="sos"><div><b>소아응급실 24시간 044-000-0119</b><p>숨쉬기 힘들어하거나, 경련이 있거나, 의식이 흐리면 병원으로 오는 동안에도 119에 먼저 전화해 주세요.</p></div>
  <div class="sos-r"><a class="btn sos-b" href="tel:0440000119">응급실 전화</a><a class="btn" href="emergency.html">응급 상황 대처 보기</a></div></div>
</section>
{blk("이용 안내", "소아응급실은 이렇게 이용해요", f'''<div class="steps">
  <div class="step"><h3>도착 · 접수</h3><p>본관 1층 소아응급실 입구로 오세요. 예약은 필요 없고, 아이 이름과 생년월일만 알려 주세요.</p></div>
  <div class="step"><h3>중증도 분류</h3><p>간호사가 아이 상태를 먼저 살피고, 급한 순서대로 진료해요. 대기 시간은 상태에 따라 달라요.</p></div>
  <div class="step"><h3>진료 · 검사</h3><p>소아응급의학과 전문의가 진료하고, 필요하면 해당 분과 교수가 함께 봐요.</p></div>
</div>''')}
{blk("준비물", "가져오면 좋아요", f'''<div class="grid2">
  <div class="card"><b>꼭 챙겨 주세요</b><ul style="margin-top:10px;font-size:15px;color:var(--sub);display:grid;gap:6px"><li>아이가 먹는 약과 약 봉투</li><li>건강보험증 또는 신분증</li><li>예방접종 기록</li><li>알레르기가 있다면 그 내용</li></ul></div>
  <div class="card"><b>있으면 좋아요</b><ul style="margin-top:10px;font-size:15px;color:var(--sub);display:grid;gap:6px"><li>아이가 좋아하는 인형이나 담요</li><li>기저귀, 여벌 옷, 젖병</li><li>열이 난 시간과 체온 기록</li><li>증상 사진이나 짧은 영상</li></ul></div>
</div>''')}
{blk("이럴 땐", "119를 먼저 불러 주세요", f'''<div class="grid3">
  {card("숨쉬기 힘들어요", "입술이 파랗거나 숨이 매우 가빠요.")}
  {card("경련이 멈추지 않아요", "5분 넘게 계속되거나 깨어나지 않아요.")}
  {card("의식이 흐려요", "불러도 반응이 없거나 축 늘어져요.")}
</div>''')}
"""
make("er.html", "소아응급실", "진료 안내", ["진료 안내", "소아응급실"], "Pediatric Emergency", "소아응급실",
     "365일 24시간, 아이만을 위한 응급실이에요.", CARE_LNB, "소아응급실", er_body)

# ------------------------------------------------------------------ 입원 · 퇴원
adm_body = f"""
{blk("입원 절차", "입원은 이렇게 진행돼요", f'''<div class="steps">
  <div class="step"><h3>입원 결정</h3><p>외래나 응급실에서 담당 교수가 입원이 필요하다고 판단하면 입원 예약을 도와드려요.</p></div>
  <div class="step"><h3>입원 수속</h3><p>본관 1층 입원원무창구에서 서류를 작성하고 병동 안내를 받아요. 평일 오전 8시 30분부터 오후 5시까지예요.</p></div>
  <div class="step"><h3>병동 입실</h3><p>담당 간호사가 병실과 생활 규칙을 설명하고, 아이와 함께 병동을 둘러봐요.</p></div>
</div>''')}
{blk("준비물", "입원할 때 챙기세요", f'''<div class="grid2">
  <div class="card"><b>아이 물건</b><ul style="margin-top:10px;font-size:15px;color:var(--sub);display:grid;gap:6px"><li>세면도구, 칫솔, 수건</li><li>갈아입을 옷과 양말</li><li>좋아하는 인형, 책, 그림 도구</li><li>평소 먹는 약</li></ul></div>
  <div class="card"><b>보호자 서류 · 물건</b><ul style="margin-top:10px;font-size:15px;color:var(--sub);display:grid;gap:6px"><li>건강보험증, 보호자 신분증</li><li>입원 안내문과 동의서</li><li>보호자 세면도구와 갈아입을 옷</li><li>휴대전화 충전기</li></ul></div>
</div>''')}
{blk("퇴원", "퇴원은 이렇게 해요", f'''<div class="steps">
  <div class="step"><h3>퇴원 결정</h3><p>담당 교수가 퇴원 날짜를 정하면, 전날 간호사가 퇴원 후 주의사항을 알려 드려요.</p></div>
  <div class="step"><h3>퇴원 약 · 서류</h3><p>퇴원 약과 다음 진료 예약, 필요한 서류를 병동에서 안내받아요.</p></div>
  <div class="step"><h3>원무 정산</h3><p>본관 1층 원무창구에서 진료비를 정산하면 퇴원이 끝나요. 퇴원은 보통 오전 11시까지예요.</p></div>
</div>''')}
{blk("면회", "면회 안내", f'''<div class="note"><b>면회 시간</b> · 평일 오후 3시 ~ 8시, 주말 오전 11시 ~ 오후 8시. 한 번에 두 명까지, 감염이 걱정되는 병동은 보호자만 들어올 수 있어요. 자세한 생활 규칙은 <a href="stay.html" style="text-decoration:underline">입원 생활</a>에서 볼 수 있어요.</div>''')}
"""
make("admission.html", "입원 · 퇴원", "진료 안내", ["진료 안내", "입원 · 퇴원"], "Admission &amp; Discharge", "입원 · 퇴원",
     "입원할 때와 퇴원할 때 해야 할 일을 순서대로 알려 드려요.", CARE_LNB, "입원 · 퇴원", adm_body)

# ------------------------------------------------------------------ 진료비 · 서류
fee_body = f"""
{blk("진료비", "진료비는 이렇게 계산돼요", f'''<div class="grid3">
  {card("외래 진료비", "건강보험이 적용되고, 만 6세 미만 아이는 본인부담이 낮아요. 정확한 금액은 진료 후 수납창구에서 확인해요.")}
  {card("입원 진료비", "입원료, 검사, 처치, 약값이 함께 계산돼요. 입원 중에도 중간 정산을 신청할 수 있어요.")}
  {card("비급여 항목", "보험이 적용되지 않는 검사와 처치는 진료 전에 먼저 설명하고 동의를 받아요.")}
</div>''')}
{blk("서류 발급", "필요한 서류를 받는 방법", f'''<div class="sched-wrap"><table class="sched">
  <thead><tr><th>서류</th><th>발급 장소</th><th>준비물</th><th>수수료</th></tr></thead>
  <tbody>
    <tr><td class="d">진단서 · 소견서</td><td>본관 1층 제증명창구</td><td>보호자 신분증, 아이 정보</td><td>진단서 20,000원 · 소견서 10,000원</td></tr>
    <tr><td class="d">진료비 영수증 · 세부내역서</td><td>수납창구 · 키오스크</td><td>보호자 신분증</td><td>무료</td></tr>
    <tr><td class="d">입퇴원 확인서</td><td>본관 1층 제증명창구</td><td>보호자 신분증</td><td>1,000원</td></tr>
    <tr><td class="d">진료기록 사본</td><td>본관 1층 제증명창구</td><td>보호자 신분증, 가족관계 확인 서류</td><td>장당 수수료 · 영상 CD 별도</td></tr>
    <tr><td class="d">출석 인정용 확인서</td><td>제증명창구 · 병원학교</td><td>학교 양식이 있으면 함께</td><td>1,000원</td></tr>
  </tbody></table></div>
<p style="margin-top:14px;font-size:14px;color:var(--sub)">수수료는 병원 기준이며 바뀔 수 있어요. 발급이 처음이라면 창구 오기 전 <a href="tel:15000000" style="text-decoration:underline">대표전화 1500-0000</a>으로 확인해 보세요.</p>''')}
{blk("지원 제도", "진료비가 부담될 때", f'''<div class="grid3">
  {card("산정특례 · 희귀질환 지원", "해당 질환이면 본인부담이 줄어요. 의료사회복지사가 신청을 도와드려요.", "support.html")}
  {card("긴급복지 · 의료비 지원", "갑자기 어려워진 가정을 위한 지원을 연결해 드려요.", "support.html")}
  {card("후원 연계", "새봄 후원금으로 치료비를 지원하는 제도가 있어요.", "give.html")}
</div>''')}
"""
make("fees.html", "진료비 · 서류", "진료 안내", ["진료 안내", "진료비 · 서류"], "Fees &amp; Documents", "진료비 · 서류",
     "진료비 계산과 서류 발급을 한곳에서 안내해요.", CARE_LNB, "진료비 · 서류", fee_body)

# ------------------------------------------------------------------ 오시는 길
dir_body = f"""
<section class="blk">
  <div class="grid2" style="align-items:center">
    {ph(320)}
    <div>
      <span class="no">주소</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">세종특별자치시 새봄대학로 18</h2>
      <p style="margin-top:10px;color:var(--sub)">새봄대학교병원 본관 · 대표전화 1500-0000<br>소아응급실 24시간 044-000-0119</p>
      <div class="btns" style="margin-top:22px"><a class="btn pri" href="tel:15000000">대표전화 걸기</a><a class="btn" href="er.html">소아응급실 안내</a></div>
    </div>
  </div>
</section>
{blk("교통편", "이렇게 오세요", f'''<div class="grid3">
  {card("대중교통", "병원 앞 정류장에 정차하는 시내 · 급행버스를 이용해요. 정류장에서 본관 입구까지 걸어서 3분이에요.", None, "버스")}
  {card("자가용", "‘새봄대학교병원 본관’을 내비게이션에 입력하세요. 소아응급실 입구는 본관 왼쪽이에요.", None, "자동차")}
  {card("병원 셔틀", "평일 오전 8시부터 오후 5시까지 30분 간격으로 병원 순환 셔틀이 다녀요.", None, "셔틀")}
</div>''')}
{blk("주차", "주차 안내", f'''<div class="grid3">
  {card("주차장", "지하 1~3층 주차장을 이용해요. 처음 30분은 무료예요.")}
  {card("진료 확인 할인", "진료 확인을 받으면 주차 요금이 할인돼요. 수납창구나 키오스크에서 등록해요.")}
  {card("소아응급실 이용", "응급실 이용 보호자는 응급실 접수 후 주차 등록을 도와드려요.")}
</div>''')}
{blk("건물 안내", "본관 층별 안내", f'''<div class="sched-wrap"><table class="sched">
  <thead><tr><th>층</th><th>안내</th></tr></thead>
  <tbody>
    <tr><td class="d">1층</td><td style="text-align:left">원무 · 접수 · 소아응급실 · 약국 · 편의점</td></tr>
    <tr><td class="d">2층</td><td style="text-align:left">소아내과 · 소아청소년과 외래 · 검사실 · 영상의학과</td></tr>
    <tr><td class="d">3층</td><td style="text-align:left">마음건강센터 · 발달센터 · 소아청소년정신과 외래</td></tr>
    <tr><td class="d">4층</td><td style="text-align:left">소아외과 외래 · 당일수술센터</td></tr>
    <tr><td class="d">5층 이상</td><td style="text-align:left">소아병동 · 신생아집중치료센터 · 병원학교</td></tr>
    <tr><td class="d">지하 1층</td><td style="text-align:left">교육실 · 식당 · 카페</td></tr>
  </tbody></table></div>''')}
"""
make("directions.html", "오시는 길", "진료 안내", ["진료 안내", "오시는 길"], "Location", "오시는 길",
     "교통편, 주차, 건물 안내를 한곳에서 볼 수 있어요.", CARE_LNB, "오시는 길", dir_body)

# ------------------------------------------------------------------ 진료과 · 센터

EXTRA = {
 "소아심장": ("숨이 차서 잘 먹지 못하거나, 입술이 파랗게 보이거나, 건강검진에서 심잡음을 들었을 때 오세요.", "심장초음파 · 심전도 · 24시간 심전도 · 심장 CT/MRI · 심도자 시술", "초음파 검사는 아이가 잠들어 있을 때 잘 되어서, 수유나 낮잠 시간을 검사 시간에 맞춰 주시면 좋아요."),
 "소아소화기 · 영양": ("복통이 2주 넘게 이어지거나, 변을 보기 힘들어하거나, 잘 먹지 못해 체중이 늘지 않을 때 오세요.", "복부 초음파 · 대변 검사 · 위내시경 · 영양 평가와 식단 상담", "아이가 최근 2주 동안 먹은 것과 변 모양을 사진이나 메모로 가져오시면 진료가 빨라져요."),
 "소아호흡기 · 알레르기": ("기침이 3주 넘게 이어지거나, 숨쉴 때 쌕쌕 소리가 나거나, 아토피 피부가 자꾸 심해질 때 오세요.", "폐기능 검사 · 알레르기 피부반응 검사 · 혈액 검사 · 흡입제 교육", "쓰고 있는 흡입기와 연고가 있으면 그대로 가져오세요. 쓰는 방법을 같이 확인해 드려요."),
 "소아내분비 · 성장": ("또래보다 키가 많이 작거나 갑자기 크고, 가슴이 일찍 나오거나, 물을 많이 마시고 소변이 잦을 때 오세요.", "성장판 X-ray(뼈나이) · 호르몬 혈액 검사 · 혈당 검사 · 갑상선 초음파", "지난 성장 기록(키·몸무게)과 부모님의 키를 알아 오시면 좋아요."),
 "소아신장": ("소변에서 거품이 많이 나거나, 열이 나는데 소변 볼 때 아파하거나, 얼굴이 자주 붓는다면 오세요.", "소변 검사 · 신장 초음파 · 혈액 검사 · 신장 조직 검사", "소변 검사는 아이가 편하게 볼 수 있도록 검사 30분 전에 물을 마시게 해 주세요."),
 "소아혈액종양": ("멍이 쉽게 들고, 얼굴이 창백하거나, 이유 없는 열과 뼈 통증이 오래갈 때 오세요.", "혈액 검사 · 골수 검사 · 영상 검사 · 항암 치료 · 조혈모세포 이식 상담", "긴 치료를 함께해요. 첫 상담은 보호자 두 분이 함께 오셔서 천천히 들으시길 권해요."),
 "소아응급": ("열이 40도 가까이 오르거나, 경련을 하거나, 숨쉬기 힘들어하면 바로 오세요.", "중증도 분류 · 응급 혈액·영상 검사 · 수액 치료 · 경련 치료", "아이가 먹은 약과 시간을 메모해 오시면 응급 진료에 큰 도움이 돼요."),
 "신생아": ("출생 직후 숨쉬기가 힘들거나, 피부가 노랗게 짙어지거나, 일찍 태어난 아기를 보살펴야 할 때 만나요.", "보육기 치료 · 호흡 보조 · 황달 광선 치료 · 성장·발달 추적 외래", "면회 전 손 씻기와 소독이 꼭 필요해요. 간호사가 순서를 알려 드려요."),
 "소아신경 · 발달": ("경련을 한 적이 있거나, 두통이 반복되거나, 말이나 걸음마가 또래보다 늦다고 느껴질 때 오세요.", "뇌파 검사 · 발달 평가 · 뇌 MRI · 언어·작업치료 연계", "경련하는 모습을 휴대전화로 짧게 찍어 오시면 진단에 도움이 돼요."),
 "소아감염 · 예방접종": ("열이 반복되거나, 접종 일정이 헷갈리거나, 해외여행 전 접종이 필요할 때 오세요.", "감염 원인 검사 · 항생제 치료 · 예방접종 · 접종 일정 상담", "접종 수첩이나 국가예방접종 앱 화면을 가져오시면 놓친 접종을 한 번에 확인해요."),
 "소아외과": ("배꼽이나 사타구니가 불룩하게 나오거나, 배가 심하게 아프고 열이 날 때 오세요.", "복부 초음파 · 복강경 수술 · 당일 수술 · 수술 후 외래", "수술 전 금식 시간은 나이에 따라 달라요. 간호사가 전날 전화로 안내해 드려요."),
 "소아정형외과": ("다친 뒤 팔다리를 쓰지 못하거나, 걸음걸이가 이상하거나, 등이 한쪽으로 기울어 보일 때 오세요.", "X-ray · 초음파 · 깁스와 부목 · 골절 수술 · 척추 측만 교정 상담", "다친 상황을 아이가 직접 말하게 해 주세요. 보호자가 보지 못한 부분을 찾을 수 있어요."),
 "소아비뇨의학과": ("야뇨증이 오래가거나, 소변 줄기가 약하거나, 고환이 만져지지 않을 때 오세요.", "소변 검사 · 방광·신장 초음파 · 요류 검사 · 포경·고환 수술", "야뇨증은 아이 잘못이 아니에요. 2주 정도 소변 일기를 쓰고 오시면 진료에 도움이 돼요."),
 "소아신경외과": ("머리를 세게 부딪친 뒤 구토나 졸림이 있거나, 머리둘레가 빠르게 커질 때 오세요.", "CT · MRI · 뇌실 션트 수술 · 두개골 수술 · 척수 질환 수술", "머리를 다쳤다면 먼저 응급실로 오세요. 신경외과 교수가 바로 연결돼요."),
 "소아이비인후과": ("귀를 자주 만지고 열이 나거나, 코를 골며 입으로 숨쉬거나, 소리에 반응이 적을 때 오세요.", "청력 검사 · 비내시경 · 고막 환기관 삽입 · 편도·아데노이드 수술", "청력 검사는 조용한 방에서 해요. 아이가 좋아하는 소리 나는 장난감을 챙겨 오세요."),
 "소아안과": ("눈이 한쪽으로 몰리거나, 눈을 자주 찡그리거나, TV에 너무 가까이 앉을 때 오세요.", "시력 검사 · 굴절 검사 · 안저 검사 · 사시 수술 · 약시 치료 안경", "안약을 넣고 검사하면 몇 시간 동안 눈이 부셔요. 모자나 선글라스를 가져오세요."),
}

def dept_list(items):
    out = ""
    for nm, desc, grp_key, chips in items:
        c = "".join(f'<a href="diseases.html">{x}</a>' for x in chips)
        dc = [d for d in DOCTORS if d[3].split(" ")[0] == nm.split(" ")[0] or d[3] == nm]
        who = " · ".join(f'<a href="{d[0]}" style="text-decoration:underline">{d[1]} {d[5].split(" ")[0]}</a>' for d in dc[:3]) or "의료진은 의료진 찾기에서 확인해요"
        e = EXTRA.get(nm)
        ex = (f'<dl class="xdl"><div><dt>이럴 때 오세요</dt><dd>{e[0]}</dd></div><div><dt>이런 검사와 치료를 해요</dt><dd>{e[1]}</dd></div><div><dt>진료 팁</dt><dd>{e[2]}</dd></div></dl>' if e else "")
        out += f'<div class="card" style="display:grid;gap:10px"><div><b style="font-size:19px">{nm}</b><p style="font-size:14px;color:var(--sub);margin-top:4px">{desc}</p></div><div class="chips">{c}</div>{ex}<p style="font-size:14px;color:var(--sub)">의료진 · {who}</p></div>'
    return f'<div class="grid2">{out}</div>'

med = [("소아심장", "선천성 심장병과 부정맥을 진단하고 치료해요.", "med", ["선천성 심장병", "심잡음", "부정맥"]),
       ("소아소화기 · 영양", "복통, 변비, 먹는 문제를 살펴요.", "med", ["복통", "변비", "영양 상담"]),
       ("소아호흡기 · 알레르기", "기침, 천식, 아토피를 오래 지켜봐요.", "med", ["천식", "아토피", "알레르기 비염"]),
       ("소아내분비 · 성장", "키와 성장, 당뇨와 갑상선을 봐요.", "med", ["저신장", "성조숙증", "소아 당뇨"]),
       ("소아신장", "요로감염과 신장 질환을 진료해요.", "med", ["요로감염", "신증후군", "야뇨증"]),
       ("소아혈액종양", "빈혈부터 소아암까지 긴 치료를 함께해요.", "med", ["빈혈", "백혈병"])]
ped = [("소아응급", "응급실에서 아이를 가장 먼저 만나요.", "ped", ["소아 발열", "경련", "탈수"]),
       ("신생아", "미숙아와 아픈 신생아를 집중 치료해요.", "ped", ["미숙아", "신생아 황달"]),
       ("소아신경 · 발달", "경련, 두통, 발달 지연을 함께 봐요.", "ped", ["열성경련", "발달 지연", "두통"]),
       ("소아감염 · 예방접종", "예방접종과 반복 감염을 상담해요.", "ped", ["예방접종", "반복 발열"])]
make("dept-ped.html", "소아청소년과", "진료과·센터", ["진료과·센터", "소아청소년과"], "Pediatrics", "소아청소년과",
     "아이의 몸을 열 개 분과로 나눠 깊게 봐요.", DEPT_LNB, "소아청소년과", dept_list(ped))

surg = [("소아외과", "탈장, 충수염, 선천성 기형 수술을 해요.", "surg", ["탈장", "충수염", "선천성 기형"]),
        ("소아정형외과", "골절과 척추, 고관절 질환을 봐요.", "surg", ["골절", "척추 측만증"]),
        ("소아비뇨의학과", "야뇨증과 요로 질환을 진료해요.", "surg", ["야뇨증", "요로 기형"]),
        ("소아신경외과", "머리와 척추 수술을 해요.", "surg", ["두부 외상", "수두증"]),
        ("소아이비인후과", "중이염, 편도, 난청을 봐요.", "surg", ["중이염", "코골이", "선천성 난청"]),
        ("소아안과", "사시와 약시, 시력 검사를 해요.", "surg", ["사시", "약시"])]
make("dept-surg.html", "소아외과", "진료과·센터", ["진료과·센터", "소아외과계"], "Pediatric Surgery", "소아외과계",
     "수술이 필요한 아이를 위한 여섯 개 진료과예요. 대부분 당일수술센터에서 짧게 입원해요.", DEPT_LNB, "소아외과계", dept_list(surg))

sup = [("소아영상의학", "아이가 놀라지 않는 초음파, CT, MRI 검사를 해요.", "sup", ["소아 초음파", "소아 MRI"]),
       ("소아마취통증", "수술과 검사를 안전하게 도와요.", "sup", ["소아 마취", "수술 후 통증 관리"]),
       ("소아재활의학", "움직임과 말, 삼키는 일을 재활해요.", "sup", ["뇌성마비", "수술 후 재활"]),
       ("진단검증의학 · 병리", "소량의 혈액으로 정확하게 검사해요.", "sup", []),
       ("약제 · 영양", "아이 몸무게에 맞춰 약을 조제하고 식단을 짜요.", "sup", []),
       ("의료사회복지 · 아동생활", "진료비, 학교, 놀이로 아이와 가족을 도와요.", "sup", [])]

centers = [("er", "소아응급의료센터", "Pediatric Emergency", "365일 24시간, 아이만을 위한 응급실이에요.", "er.html", "소아응급"),
           ("nicu", "신생아집중치료센터", "NICU", "가장 작은 아기를 위한 집중 치료를 해요.", "doctor-find.html", "신생아"),
           ("heart", "소아심장센터", "Heart", "선천성 심장병 진단부터 수술까지 한곳에서 해요.", "doctor-yoon.html", "소아심장"),
           ("cancer", "소아암 · 혈액센터", "Cancer · Blood", "긴 치료를 함께 걷는 팀이에요.", "doctor-find.html", "소아혈액종양"),
           ("dev", "발달센터", "Development", "말, 움직임, 배움이 느린 아이를 평가하고 치료해요.", "doctor-oh.html", "소아신경 · 발달"),
           ("mind", "마음건강센터", "Mind", "소아청소년정신과와 상담, 놀이치료를 함께해요.", "dept.html", "소아청소년정신과"),
           ("day", "소아외과 · 당일수술센터", "Day Surgery", "짧게 입원하고 빨리 집으로 돌아가요.", "doctor-find.html", "소아외과")]
cen_html = "".join(
    f'<article class="card" id="{k}" style="scroll-margin-top:90px"><small style="color:var(--sub);font-family:var(--serif)">{en}</small><h3 style="font-size:22px;font-weight:700;margin-top:4px">{nm}</h3><p style="margin-top:8px;color:var(--sub)">{desc}</p><div class="btns" style="margin-top:16px"><a class="btn pri" href="{lnk}">자세히 보기</a><a class="btn" href="doctor-find.html">의료진</a><a class="btn" href="reserve.html">예약</a></div></article>'
    for k, nm, en, desc, lnk, dp in centers)
make("centers.html", "전문센터", "진료과·센터", ["진료과·센터", "전문센터"], "Pediatric Centers", "전문센터",
     "분야마다 전문 센터가 함께 진료해요.", DEPT_LNB, "전문센터", f'<div class="grid2">{cen_html}</div>')

# ------------------------------------------------------------------ 칭찬합니다
PR_JS = """<script>
(function(){var f=document.getElementById('pf'),ok=document.getElementById('pok');
f.addEventListener('submit',function(e){e.preventDefault();var t=f.querySelector('textarea').value.trim(),w=f.querySelector('select').value;
var d=document.createElement('div');d.className='card';d.innerHTML='<p></p><small style="color:var(--faint)"></small>';d.querySelector('p').textContent=t;d.querySelector('small').textContent='보호자 · 방금 · '+w;
document.getElementById('pl').insertBefore(d,document.getElementById('pl').firstChild);ok.hidden=false;f.reset()});})();
</script>"""
prs = [("아이가 병원을 무서워했는데, 눈높이를 맞춰 천천히 설명해 주셔서 진료실에서 웃고 나왔어요.", "이서하 교수 · 2026.11"),
       ("검사 결과를 그림으로 그려 가며 설명해 주셔서 저도 아이도 이해할 수 있었어요.", "오세린 교수 · 2026.12"),
       ("한밤중 응급실에서 아이를 안심시키며 끝까지 살펴 주셔서 감사해요.", "김도현 교수 · 2026.12"),
       ("수술 전날 아이에게 직접 병실을 보여 주셔서 덕분에 편안히 잠들었어요.", "최재원 교수 · 2026.11"),
       ("작은 심장 소리를 오래 들어 주시고 걱정을 차근차근 풀어 주셨어요.", "윤서준 교수 · 2026.10"),
       ("낯을 가리는 아이가 놀이방에서 간호사 선생님과 친구가 됐어요. 소아병동 모든 선생님께 고마워요.", "소아병동 · 2026.12")]
pr_cards = "".join(f'<div class="card"><p>{t}</p><small style="color:var(--faint)">보호자 · {w}</small></div>' for t, w in prs)
dopts = "".join(f"<option>{d[1]} {d[5].split(' ')[0]}</option>" for d in DOCTORS) + "<option>간호팀</option><option>병원 직원</option>"
pr_body = f"""
{blk("보호자가 남긴 이야기", "고마운 마음을 전해요", f'<div class="grid2" id="pl">{pr_cards}</div>', "남겨 주신 글은 해당 의료진과 팀에 전해져요.")}
<section class="blk" id="write">
  <div class="blk-h"><div><span class="no">칭찬 남기기</span><h2>고마운 분께 한마디</h2></div></div>
  <form id="pf" class="fform">
    <label>누구에게 전할까요?<select required>{dopts}</select></label>
    <label class="full">전하고 싶은 말<textarea rows="4" required placeholder="고마웠던 순간을 적어 주세요"></textarea></label>
    <div class="full"><button class="btn pri" type="submit">칭찬 남기기</button></div>
  </form>
  <p id="pok" hidden class="note" style="margin-top:16px"><b>전해졌어요.</b> 고마운 마음을 남겨 주셔서 감사해요. 위 목록에 먼저 보여 드렸어요.</p>
</section>
"""
make("praise.html", "칭찬합니다", "의료진", ["의료진", "칭찬합니다"], "Compliments", "칭찬합니다",
     "고마운 분께 마음을 전해 주세요.", DOC_LNB, "칭찬합니다", pr_body, script=PR_JS)

# ------------------------------------------------------------------ 보호자 안내: 입원 생활 · 편의시설 · 보호자 지원 · FAQ
stay_body = f"""
{blk("하루 일과", "병동의 하루", f'''<div class="sched-wrap"><table class="sched">
  <thead><tr><th>시간</th><th>일과</th></tr></thead>
  <tbody>
    <tr><td class="d">오전 7시</td><td style="text-align:left">체온 · 혈압 확인, 아침 약</td></tr>
    <tr><td class="d">오전 8시</td><td style="text-align:left">아침 식사</td></tr>
    <tr><td class="d">오전 9시 ~ 11시</td><td style="text-align:left">교수 회진, 검사, 병원학교 수업</td></tr>
    <tr><td class="d">낮 12시</td><td style="text-align:left">점심 식사</td></tr>
    <tr><td class="d">오후 2시 ~ 5시</td><td style="text-align:left">놀이방 · 아동생활 프로그램, 치료</td></tr>
    <tr><td class="d">오후 6시</td><td style="text-align:left">저녁 식사</td></tr>
    <tr><td class="d">오후 9시</td><td style="text-align:left">소등, 아이가 잠들 준비를 해요</td></tr>
  </tbody></table></div>''')}
{blk("병실", "병실과 보호자", f'''<div class="grid3">
  {card("병실", "1~2인실과 다인실이 있어요. 소아 감염 예방을 위해 병실은 아이와 같은 연령대로 배정해요.")}
  {card("보호자 상주", "아이마다 보호자 한 분이 함께 지낼 수 있어요. 보호자용 간이침대가 준비돼요.")}
  {card("놀이방 · 병원학교", "치료 일정이 없는 시간에는 놀이방과 병원학교를 이용해요.", "school.html")}
</div>''')}
{blk("식사 · 생활", "식사와 생활 규칙", f'''<div class="grid2">
  {card("식사", "아이 식사는 영양팀이 연령과 질환에 맞춰 준비해요. 보호자 식사는 병동 식당에서 신청해요.")}
  {card("외출 · 외박", "외출과 외박은 담당 교수 허락이 필요해요. 간호사에게 미리 말씀해 주세요.")}
  {card("감염 예방", "병실에 들어오기 전과 나갈 때 손을 씻어 주세요. 발열이나 기침이 있으면 방문을 미뤄 주세요.")}
  {card("귀중품", "귀중품은 가져오지 않는 게 좋아요. 분실은 병원이 책임지기 어려워요.")}
</div>''')}
<section class="blk"><div class="note"><b>입원 전에 한 번 더</b> · 입원 수속과 준비물은 <a href="admission.html" style="text-decoration:underline">입원 · 퇴원</a>에서 볼 수 있어요.</div></section>
"""
make("stay.html", "입원 생활", "보호자 안내", ["보호자 안내", "입원 생활"], "Hospital Stay", "입원 생활",
     "아이와 보호자가 병동에서 어떻게 지내는지 알려 드려요.", GUARD_LNB, "입원 생활", stay_body)

fac_body = f"""
{blk("편의시설", "병원 안에서 이용할 수 있어요", f'''<div class="sched-wrap"><table class="sched">
  <thead><tr><th>시설</th><th>위치</th><th>이용 시간</th></tr></thead>
  <tbody>
    <tr><td class="d">약국</td><td>본관 1층</td><td>평일 오전 8시 30분 ~ 오후 6시 · 토 오전</td></tr>
    <tr><td class="d">편의점</td><td>본관 1층</td><td>오전 7시 ~ 오후 10시</td></tr>
    <tr><td class="d">카페</td><td>본관 지하 1층</td><td>오전 8시 ~ 오후 6시</td></tr>
    <tr><td class="d">식당</td><td>본관 지하 1층</td><td>아침 7시 30분 ~ 9시, 점심 11시 30분 ~ 1시 30분, 저녁 5시 30분 ~ 7시</td></tr>
    <tr><td class="d">수유실 · 기저귀 교환대</td><td>각 층 엘리베이터 옆</td><td>24시간</td></tr>
    <tr><td class="d">보호자 휴게실 · 세탁실</td><td>소아병동 각 층</td><td>24시간</td></tr>
    <tr><td class="d">어린이 놀이방</td><td>본관 2층 · 소아병동</td><td>오전 9시 ~ 오후 5시</td></tr>
    <tr><td class="d">은행 ATM · 키오스크</td><td>본관 1층</td><td>24시간</td></tr>
  </tbody></table></div>''')}
{blk("편하게", "함께 알아 두세요", f'''<div class="grid3">
  {card("휠체어 · 유모차 대여", "본관 1층 안내데스크에서 빌릴 수 있어요. 신분증을 맡겨 주세요.")}
  {card("무료 와이파이", "병원 안 어디서나 ‘SAEBOM_FREE’를 선택하면 돼요.")}
  {card("외국어 안내", "영어와 중국어 안내가 필요하면 안내데스크에 말씀해 주세요.")}
</div>''')}
"""
make("facilities.html", "편의시설", "보호자 안내", ["보호자 안내", "편의시설"], "Facilities", "편의시설",
     "약국, 식당, 수유실, 보호자 휴게실이 어디 있는지 알려 드려요.", GUARD_LNB, "편의시설", fac_body)

sup_body = f"""
{blk("함께하는 사람들", "아이만큼 보호자도 돌봐요", f'''<div class="grid3">
  {card("의료사회복지사", "진료비, 돌봄, 학교 문제를 함께 풀어요. 본관 2층 사회사업팀을 찾아 주세요.", None, "상담")}
  {card("아동생활전문가", "놀이로 아이가 검사와 치료를 이해하도록 도와요.", "tour.html", "놀이")}
  {card("마음 상담", "아픈 아이를 돌보는 보호자의 마음도 상담해요.", "mind.html", "마음")}
</div>''')}
{blk("지원 제도", "받을 수 있는 지원", f'''<div class="grid2">
  {card("산정특례 · 희귀질환 지원", "해당 질환이면 본인부담이 줄어요. 신청 서류를 함께 챙겨 드려요.", "fees.html")}
  {card("긴급복지 · 의료비 지원", "갑자기 어려워진 가정을 위해 공공 · 민간 지원을 연결해요.", "fees.html")}
  {card("교육 지원", "입원이나 치료로 학교에 못 가는 아이를 위해 병원학교와 출석 인정을 도와요.", "school.html")}
  {card("보호자 교실", "아이를 돌보는 방법, 응급처치, 형제자매 마음 돌봄을 함께 배워요.", "education.html")}
</div>''')}
<section class="blk">
  <div class="blk-h"><div><span class="no">문의</span><h2>상담이 필요하면</h2></div></div>
  <div class="btns"><a class="btn pri" href="tel:0440000150">전화 상담 044-000-0150</a><a class="btn" href="reserve.html#consult">첫방문 상담 신청</a></div>
</section>
"""
make("support.html", "보호자 지원", "보호자 안내", ["보호자 안내", "보호자 지원"], "Family Support", "보호자 지원",
     "아이를 돌보는 보호자도 혼자가 아니에요.", GUARD_LNB, "보호자 지원", sup_body)

FAQ_ALL = [
 ("진료 · 예약", [("진료는 예약해야 하나요?", "외래는 예약하고 오시는 게 좋아요. 응급일 때는 예약 없이 소아응급실로 오세요."),
                  ("처음 가는데 어느 과로 가야 할지 모르겠어요.", "첫방문 상담을 신청하면 상담 간호사가 맞는 진료과를 알려 드려요."),
                  ("진료 결과를 어떻게 확인하나요?", "내 아이 차트에서 검사 결과와 진료 기록을 볼 수 있어요.")]),
 ("입원 · 퇴원", [("보호자는 몇 명까지 함께 있을 수 있나요?", "상주 보호자는 아이당 한 명이에요. 면회는 한 번에 두 명까지예요."),
                  ("퇴원 시간은 언제인가요?", "보통 오전 11시까지예요. 담당 간호사가 전날 알려 드려요.")]),
 ("진료비 · 서류", [("진단서는 어디서 받나요?", "본관 1층 제증명창구에서 받아요. 보호자 신분증을 가져오세요."),
                    ("진료비 영수증을 다시 받을 수 있나요?", "수납창구나 키오스크에서 다시 출력할 수 있어요.")]),
 ("편의 · 이용", [("주차 요금은 어떻게 되나요?", "처음 30분은 무료이고, 진료 확인을 받으면 할인돼요."),
                  ("아기 수유실이 있나요?", "각 층 엘리베이터 옆에 수유실과 기저귀 교환대가 있어요.")]),
]
FAQ_JS = """<script>
(function(){var q=document.getElementById('fq'),ds=[].slice.call(document.querySelectorAll('.acc details')),secs=[].slice.call(document.querySelectorAll('[data-fs]'));
q.addEventListener('input',function(){var v=q.value.trim();ds.forEach(function(d){d.hidden=v&&d.textContent.indexOf(v)<0});secs.forEach(function(s){s.hidden=![].slice.call(s.querySelectorAll('details')).some(function(d){return !d.hidden})})})})();
</script>"""
faq_body = '<section class="blk"><div class="sch"><input id="fq" type="search" placeholder="궁금한 말을 입력해 보세요" aria-label="질문 검색"></div></section>' + "".join(
    f'<div data-fs>{blk("", t, faq(l))}</div>' for t, l in FAQ_ALL) + '<section class="blk"><div class="note"><b>찾는 답이 없나요?</b> · 대표전화 <a href="tel:15000000" style="text-decoration:underline">1500-0000</a>으로 문의해 주세요. 평일 오전 8시 30분부터 오후 5시 30분까지 받아요.</div></section>'
make("faq.html", "자주 묻는 질문", "보호자 안내", ["보호자 안내", "자주 묻는 질문"], "FAQ", "자주 묻는 질문",
     "보호자들이 자주 묻는 말을 모았어요.", GUARD_LNB, "자주 묻는 질문", faq_body, script=FAQ_JS)

# ------------------------------------------------------------------ 푸터 페이지: 방침 · 권리 · 접근성 · 진료협력 · 내 아이 차트
LEG_LNB = []
def legal(fname, title, en, lead, secs):
    body = "".join(blk("", h, f'<div style="font-size:15px;color:#3a3e43;line-height:1.85;display:grid;gap:10px">{"".join(f"<p>{p}</p>" for p in ps)}</div>') for h, ps in secs)
    make(fname, title, "새봄 소개", ["새봄 소개", title], en, title, lead, ABOUT_LNB, "", body)

ABOUT_LNB = [("인사말 · 비전", "greeting.html"), ("대학과 의료재단", "structure.html"), ("온마루 그룹", "group.html"),
             ("연구 · 임상시험", "research.html"), ("교육", "education.html"), ("소식 · 공지", "news.html"),
             ("후원 · 자원봉사", "give.html"), ("직업 인터뷰", "interview.html"), ("채용", "careers.html")]

legal("privacy.html", "개인정보 처리방침", "Privacy Policy", "새봄대학교병원이 개인정보를 어떻게 다루는지 알려 드려요.",
      [("1. 수집하는 정보", ["진료예약과 상담을 위해 이름, 생년월일, 연락처를 수집해요. 진료 과정에서 건강 정보가 생기면 의료법에 따라 보관해요."]),
       ("2. 이용 목적", ["진료 · 예약 · 상담 안내, 진료비 정산, 서비스 개선을 위해서만 써요."]),
       ("3. 보관 기간", ["진료기록은 의료법이 정한 기간 동안 보관하고, 예약 상담 정보는 상담이 끝나면 지체 없이 파기해요."]),
       ("4. 아이의 정보", ["만 14세 미만 아이의 정보는 보호자 동의를 받아 처리해요. 보호자는 언제든 열람, 정정, 삭제를 요청할 수 있어요."]),
       ("5. 문의", ["개인정보 보호책임자: 정보보호팀 · 대표전화 1500-0000"])])
legal("rights.html", "환자 권리와 의무", "Patient Rights", "아이와 보호자가 가지는 권리와 함께 지켜 주실 일이에요.",
      [("환자의 권리", ["아이는 존중받으며 안전하고 질 높은 진료를 받을 권리가 있어요.", "보호자는 아이의 병과 치료에 대해 알기 쉽게 설명을 듣고, 치료를 선택하거나 거절할 수 있어요.", "개인 정보와 진료 기록은 비밀이 보장돼요."]),
       ("환자와 보호자의 의무", ["아이의 증상과 병력, 먹는 약을 정확히 알려 주세요.", "다른 환자와 의료진을 존중해 주세요.", "병원 규칙과 안내를 따라 주세요."]),
       ("고충 처리", ["불편한 점은 환자지원팀 또는 칭찬합니다 · 고객의 소리로 알려 주세요. 영업일 기준 3일 안에 답해 드려요."])])
legal("accessibility.html", "웹 접근성", "Accessibility", "누구나 쉽게 읽고 쓸 수 있는 홈페이지를 만들고 있어요.",
      [("이렇게 지키고 있어요", ["이미지에는 대체 텍스트를 달고, 키보드만으로도 메뉴를 쓸 수 있게 했어요.", "글자 크기는 화면 위쪽 ‘글자 크기’ 버튼으로 키우거나 줄일 수 있어요.", "색에만 의존하지 않고 글자와 아이콘으로도 함께 알려요."]),
       ("불편을 겪으셨다면", ["접근성 문의: 대표전화 1500-0000 · 평일 오전 8시 30분 ~ 오후 5시 30분"])])

ref_body = f"""
{blk("진료협력센터", "의료기관과 함께 아이를 돌봐요", f'''<div class="grid3">
  {card("진료의뢰 · 회송", "의뢰서를 보내시면 진료 일정을 빠르게 잡고, 진료 후 회송서로 결과를 알려 드려요.")}
  {card("응급 전원", "소아응급 전원은 24시간 응급실로 직접 연락해 주세요. 044-000-0119", "tel:0440000119")}
  {card("전문의 상담", "진료 전에 교수와 전화로 상담할 수 있어요. 진료협력센터가 연결해 드려요.")}
</div>''')}
{blk("연락처", "진료협력센터", f'<div class="btns"><a class="btn pri" href="tel:0440000160">진료협력센터 044-000-0160</a><a class="btn" href="er.html">소아응급실 안내</a></div><p style="margin-top:12px;font-size:14px;color:var(--sub)">평일 오전 8시 30분 ~ 오후 5시 30분 · 본관 1층</p>')}
"""
make("referral.html", "진료협력", "진료 안내", ["진료 안내", "진료협력"], "Referral", "진료협력",
     "지역 병 · 의원 의료진을 위한 안내예요.", CARE_LNB, "", ref_body)

chart_body = f"""
{blk("내 아이 차트", "우리 아이 진료 기록을 한눈에", f'''<div class="grid3">
  {card("진료 · 검사 결과", "진료 기록, 검사 결과, 처방 내역을 볼 수 있어요.")}
  {card("예약 · 일정", "다음 진료 일정을 확인하고 바꿀 수 있어요.", "reserve.html")}
  {card("예방접종 기록", "맞은 백신과 다음 접종 시기를 알려 드려요.", "vaccines.html")}
</div>''')}
{blk("이용 방법", "이렇게 시작해요", f'''<div class="steps">
  <div class="step"><h3>본인 확인</h3><p>병원을 한 번이라도 방문한 보호자가 휴대전화 인증으로 가입해요.</p></div>
  <div class="step"><h3>아이 등록</h3><p>진료받은 아이의 등록번호를 입력하면 차트가 연결돼요.</p></div>
  <div class="step"><h3>확인</h3><p>진료 결과는 진료 다음 날부터 볼 수 있어요.</p></div>
</div>''')}
<section class="blk"><div class="note"><b>처음 이용이 어렵다면</b> · 본관 1층 원무창구나 대표전화 <a href="tel:15000000" style="text-decoration:underline">1500-0000</a>에서 도와드려요.</div></section>
"""
make("mychart.html", "내 아이 차트", "진료 안내", ["진료 안내", "내 아이 차트"], "My Child's Chart", "내 아이 차트",
     "진료 기록과 예약을 보호자가 한곳에서 확인해요.", CARE_LNB, "", chart_body)


# ------------------------------------------------------------------ 진료과 소개 (소아청소년정신과 dept.html과 같은 틀)
def dept_page(fname, title, en, grp, headline, desc, chips, subs, centers_, prep, news, loc, loc_note, lnb_on):
    n = [0]
    def no(t):
        n[0] += 1
        return f'{"①②③④⑤⑥⑦⑧⑨"[n[0]-1]} {t}'
    docs = [d for d in DOCTORS if d[4] == grp]
    chip_html = "".join(f'<a href="diseases.html">{c}</a>' for c in chips)
    out = f"""
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div>
      <span class="no">{no("과 소개")}</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">{headline}</h2>
      <p style="margin-top:12px;color:var(--sub)">{desc}</p>
      <div class="btns" style="margin-top:24px"><a class="btn pri" href="reserve.html">진료예약</a><a class="btn" href="#docs">의료진 보기</a><a class="btn" href="#sched">진료시간표</a></div>
    </div>
    <div class="ph" style="height:300px;border-radius:var(--r)"></div>
  </div>
</section>
<section class="blk">
  <div class="blk-h"><div><span class="no">{no("주요 질환")}</span><h2>이런 아이가 와요</h2><p>누르면 질환 설명과 이 질환을 보는 의료진으로 이어져요.</p></div></div>
  <div class="chips">{chip_html}</div>
</section>
"""
    if subs:
        out += f'<section class="blk"><div class="blk-h"><div><span class="no">{no("세부 분과")}</span><h2>세부 분과</h2></div></div>{dept_list(subs)}</section>'
    if docs:
        cards = "".join(doc_card(d) for d in docs)
        out += f'<section class="blk" id="docs"><div class="blk-h"><div><span class="no">{no("의료진")}</span><h2>{title} 의료진</h2></div><a class="more" href="doctor-find.html?dept={grp}">전체 보기 →</a></div><div class="grid3">{cards}</div></section>'
        rows = ""
        for d in docs:
            for k, ap in enumerate(("오전", "오후")):
                cells = "".join('<td><i class="o"></i></td>' if f"{day} {ap}" in d[9] else '<td class="x">–</td>' for day in SCHED_COLS)
                first = f'<td class="d" rowspan="2">{d[1]} {d[5].split(" ")[0]}</td>' if k == 0 else ""
                rows += f"<tr>{first}<td>{ap}</td>{cells}</tr>"
        tbl = f'<thead><tr><th>의료진</th><th></th><th>월</th><th>화</th><th>수</th><th>목</th><th>금</th><th>토</th></tr></thead><tbody>{rows}</tbody>'
    else:
        out += f'<section class="blk" id="docs"><div class="blk-h"><div><span class="no">{no("의료진")}</span><h2>{title} 의료진</h2></div><a class="more" href="doctor-find.html">의료진 찾기 →</a></div><div class="card"><b>담당 의료진은 진료 상담 때 안내해 드려요</b><p style="font-size:14px;color:var(--sub);margin-top:6px">예약 전에 대표전화 1500-0000으로 문의하시면 상담 간호사가 맞는 교수를 연결해 드려요.</p><div class="btns" style="margin-top:14px"><a class="btn pri" href="reserve.html#consult">첫방문 상담 신청</a><a class="btn" href="doctor-find.html">의료진 찾기</a></div></div></section>'
        tbl = '<thead><tr><th>구분</th><th>시간</th></tr></thead><tbody><tr><td class="d">평일</td><td style="text-align:left">오전 8시 30분 ~ 오후 5시 30분 (점심 12:30 ~ 1:30)</td></tr><tr><td class="d">토요일</td><td style="text-align:left">오전 8시 30분 ~ 낮 12시 30분</td></tr><tr><td class="d">일 · 공휴일</td><td style="text-align:left">외래 휴진 · 소아응급실은 24시간</td></tr></tbody>'
    out += f'<section class="blk" id="sched"><div class="blk-h"><div><span class="no">{no("진료시간표")}</span><h2>이번 주 진료시간표</h2><p>휴진은 공지로 알려 드려요.</p></div><a class="more" href="schedule.html">전체 시간표 →</a></div><div class="sched-wrap"><table class="sched">{tbl}</table></div></section>'
    cc = "".join(f'<a class="card" href="{h}"><b>{t}</b><p style="font-size:14px;color:var(--sub);margin-top:6px">{d}</p></a>' for t, d, h in centers_)
    out += f'<section class="blk"><div class="blk-h"><div><span class="no">{no("함께 보는 곳")}</span><h2>함께 진료하는 센터</h2></div></div><div class="grid3">{cc}</div></section>'
    pp = "".join(f'<a class="card" href="prepare.html"><b>{t}</b><p style="font-size:14px;color:var(--sub);margin-top:6px">{d}</p></a>' for t, d in prep)
    out += f'<section class="blk"><div class="blk-h"><div><span class="no">{no("진료 준비")}</span><h2>처음 오기 전에 같이 봐요</h2></div></div><div class="grid2">{pp}</div></section>'
    nn = "".join(f'<a class="card" href="{h}"><small style="color:var(--sub)">{s}</small><p style="margin-top:6px;font-weight:700">{t}</p></a>' for s, t, h in news)
    out += f'<section class="blk"><div class="blk-h"><div><span class="no">{no("연구 · 소식")}</span><h2>{title} 소식</h2></div><a class="more" href="news.html">더 보기 →</a></div><div class="grid3">{nn}</div></section>'
    out += f'<section class="blk"><div class="blk-h"><div><span class="no">{no("위치")}</span><h2>찾아오는 길</h2></div></div><div class="grid2" style="align-items:center"><div class="ph" style="height:240px;border-radius:var(--r)"></div><div><p style="font-size:18px;font-weight:700">{loc}</p><p style="margin-top:6px;color:var(--sub)">{loc_note}</p></div></div></section>'
    make(fname, title, "진료과·센터", ["진료과·센터", title], en, title, headline, DEPT_LNB, lnb_on, out)

dept_page("dept-med.html", "소아내과", "Pediatric Medicine", "med", "아이의 몸속 장기를 여섯 개 분과로 나눠 깊게 봅니다",
          "소아 심장 · 소화기 · 호흡기 · 내분비 · 신장 · 혈액종양을 분과별 교수가 함께 진료해요. 오래 지켜봐야 하는 병을 아이의 성장에 맞춰 이어서 돌봐요.",
          ["선천성 심장병", "천식", "아토피", "복통 · 변비", "저신장", "요로감염", "빈혈"], med,
          [("소아심장센터", "선천성 심장병 진단부터 수술까지", "centers.html#heart"), ("소아암 · 혈액센터", "긴 치료를 함께 걷는 팀", "centers.html#cancer"), ("소아응급의료센터", "365일 24시간, 아이만을 위한 응급실", "centers.html#er")],
          [("첫 외래 받는 날", "보호자용 · 무엇을 가져오고 무엇을 묻는지"), ("검사 받는 날", "채혈 · 초음파 · 심전도, 아이와 함께 읽기")],
          [("공지", "연말연시 외래 진료 일정 변경 안내", "news.html"), ("보호자 교실", "1월 보호자 교실 — 응급처치 실습", "education.html"), ("연구", "소아 유전체 진단 시간 줄이기 연구", "research.html")], "본관 2층 소아내과 외래", "접수 후 대기실에서 아이 이름으로 불러 드려요.", "소아내과")
dept_page("dept-ped.html", "소아청소년과", "Pediatrics", "ped", "처음 온 아이도, 응급한 아이도 가장 먼저 만나요",
          "신생아부터 만 18세까지 열 · 기침 · 경련처럼 갑자기 아픈 아이와 발달이 걱정되는 아이를 먼저 보고, 필요하면 맞는 진료과로 이어 드려요.",
          ["열성경련", "발달 지연", "소아 발열", "탈수", "신생아 황달", "예방접종"], ped,
          [("소아응급의료센터", "365일 24시간, 아이만을 위한 응급실", "centers.html#er"), ("신생아집중치료센터", "가장 작은 아기를 위한 집중 치료", "centers.html#nicu"), ("발달센터", "말 · 움직임 · 배움이 느린 아이", "centers.html#dev")],
          [("첫 외래 받는 날", "보호자용 · 무엇을 가져오고 무엇을 묻는지"), ("검사 받는 날", "채혈 · 초음파 · 심전도, 아이와 함께 읽기")],
          [("공지", "연말연시 외래 진료 일정 변경 안내", "news.html"), ("보호자 교실", "1월 보호자 교실 — 응급처치 실습", "education.html"), ("연구", "소아 유전체 진단 시간 줄이기 연구", "research.html")], "본관 1층 소아청소년과 외래 · 소아응급실", "접수 후 대기실에서 아이 이름으로 불러 드려요.", "소아청소년과")
dept_page("dept-surg.html", "소아외과", "Pediatric Surgery", "surg", "수술이 필요한 아이도 짧게 입원하고 빨리 집으로",
          "소아외과 · 정형외과 · 비뇨의학과 · 신경외과 · 이비인후과 · 안과가 함께해요. 대부분의 수술은 당일수술센터에서 짧게 입원하고, 마취는 소아마취 전문 교수가 맡아요.",
          ["탈장", "충수염", "골절", "척추 측만증", "야뇨증", "중이염", "코골이", "사시", "두부 외상"], surg,
          [("소아외과 · 당일수술센터", "짧게 입원하고 빨리 집으로", "centers.html#day"), ("소아응급의료센터", "다친 날 가장 먼저 만나는 곳", "centers.html#er"), ("병원학교", "입원 중 학습과 학교 연계", "school.html")],
          [("수술 받는 날", "금식 · 마취 · 회복실, 아이와 함께 읽기"), ("입원 전 준비", "준비물과 입원 수속 순서")],
          [("공지", "연말연시 외래 진료 일정 변경 안내", "news.html"), ("보호자 칼럼", "수술 전날 밤 아이에게 해 줄 말", "column.html"), ("영상", "수술 받는 날 미리 보기", "videos.html")],
          "본관 4층 소아외과 외래 · 당일수술센터", "수술 일정은 외래에서 교수와 정해요.", "소아외과")


# ------------------------------------------------------------------ 간호부 (진료지원 대체)
NURSE_PLACES = [
 ("N-01", "소아응급실", "본관 1층", "365일 24시간", "아이가 가장 놀란 순간에, 가장 먼저 만나는 간호사",
  "응급실에 들어오면 간호사가 먼저 아이 눈높이로 앉아 이름을 묻고, 숨 · 열 · 의식 상태를 1분 안에 살펴 급한 순서를 정해요.",
  ["중증도 분류: 가장 급한 아이를 먼저 진료실로 연결해요", "열 · 경련 · 탈수 응급 처치와 수액 치료를 도와요", "보호자 곁에서 지금 무슨 검사를 왜 하는지 바로바로 설명해요"],
  "무서운 건 병이 아니라 모르는 거예요. 먼저 설명해 드릴게요.", "먹은 약 이름과 시간, 아이가 쓰던 인형을 챙겨 오세요."),
 ("N-02", "신생아집중치료실", "본관 5층", "24시간 · 면회 시간 별도", "가장 작은 아기 곁을 밤새 지키는 간호사",
  "보육기 안에서 숨 쉬고 먹고 자라는 모든 순간을 기록해요. 아기의 체온 · 호흡 · 수유량을 시간 단위로 살피고, 부모님이 안아 줄 수 있는 날을 함께 기다려요.",
  ["보육기 안 아기의 호흡 · 심박 · 체온을 24시간 살펴요", "캥거루 케어(피부 맞닿기)를 부모님과 함께해요", "퇴원 전 수유 · 목욕 · 응급 상황 교육을 여러 번 나눠 해요"],
  "오늘 아기가 몇 g 늘었는지, 제일 먼저 알려 드리고 싶어요.", "면회 전 손 씻기와 소독이 꼭 필요해요. 간호사가 순서를 알려 드려요."),
 ("N-03", "외래 · 검사실", "본관 2층", "평일 8:30–17:30 · 토 12:30까지", "접수부터 검사까지, 기다리는 시간을 덜 무섭게",
  "진료 전 키 · 몸무게 · 체온을 재고 지금 어디가 불편한지 먼저 들어요. 채혈 · 초음파 · 심전도 같은 검사는 아이가 놀라지 않게 순서와 소리를 미리 보여 줘요.",
  ["진료 전 문진: 아이 이야기를 먼저 듣고 의료진에게 전달해요", "채혈 · 초음파 · 심전도 검사를 놀이처럼 설명하며 도와요", "검사 결과와 다음 예약을 보호자께 다시 한 번 정리해 드려요"],
  "주사 맞을 때 숨을 같이 후— 하고 내쉬어 봐요. 금방 끝나요.", "검사 전 수유 · 낮잠 시간을 알려 주시면 검사 순서를 맞춰 드려요."),
 ("N-04", "당일수술센터 · 회복실", "본관 4층", "평일 7:30–18:00", "수술 전 손을 잡고, 눈 뜨는 순간 곁에 있는 간호사",
  "수술 당일 아침 금식 · 활력징후를 확인하고 수술실 앞까지 함께 가요. 회복실에서는 아이가 깨어날 때까지 곁을 지키며 통증과 구토를 살펴요.",
  ["수술 전 금식 · 알레르기 · 복용약을 다시 확인해요", "마취에서 깨어나는 동안 통증 · 구토 · 호흡을 살펴요", "집에 가서 지켜볼 점을 보호자와 함께 글로 정리해요"],
  "눈을 떴을 때 제일 먼저 본 얼굴이 제 얼굴이면 좋겠어요.", "수술 전날 간호사가 전화로 금식 시간을 안내해 드려요."),
 ("N-05", "소아병동", "본관 6층", "24시간 · 보호자 1인 상주", "아픈 아이의 하루를 가장 오래 함께하는 간호사",
  "아침 체온과 맥박, 약과 주사, 식사, 낮잠과 놀이까지 입원 생활 전체를 챙겨요. 밤에도 라운딩을 돌며 아이가 깊이 잠들었는지 확인해요.",
  ["정해진 시간에 약 · 수액 · 활력징후를 확인해요", "통증을 얼굴 그림 척도로 물어보고 약을 조절해요", "보호자 교육: 약 먹이기 · 열 재기 · 퇴원 후 돌봄을 알려 드려요"],
  "아프다고 말해 줘서 고마워요. 그게 가장 큰 도움이에요.", "아이가 쓰던 베개 · 이불 · 인형을 가져오면 첫날 밤이 덜 낯설어요."),
 ("N-06", "소아혈액종양병동", "본관 7층", "24시간 · 청정 병동", "긴 치료를 함께 걷는 간호사",
  "항암 치료는 몇 주 몇 달을 함께해요. 간호사가 치료 일정 · 부작용 · 감염 예방을 하나하나 기록하고, 아이와 가족이 지치지 않도록 일상의 리듬을 같이 만들어요.",
  ["항암제 투여 전후 부작용을 꼼꼼히 확인해요", "감염 예방을 위해 병실 청결 · 면회 · 음식 관리를 도와요", "치료 중 학교 · 놀이를 이어 갈 수 있게 병원학교와 연결해요"],
  "오늘 하루 잘 버틴 것만으로 충분해요. 내일도 같이 해요.", "면회객은 손 씻기와 마스크가 필요해요. 병동 입구에서 안내해 드려요."),
 ("N-07", "마음건강센터", "본관 3층", "평일 9:00–17:00", "말로 다 못 하는 마음을 먼저 알아채는 간호사",
  "첫 상담 전 아이가 편하게 앉을 수 있도록 놀이방에서 먼저 시간을 보내요. 간호사는 아이 이야기를 그림 · 놀이로 듣고, 보호자에게는 집에서 해 볼 수 있는 일을 알려 드려요.",
  ["초진 면담: 아이와 보호자의 이야기를 따로 또 같이 들어요", "심리 검사와 놀이 치료가 편안하게 이어지게 도와요", "학교 · 가정 연계: 선생님께 전달할 안내문을 함께 정리해요"],
  "괜찮지 않아도 괜찮아요. 여기서는 천천히 말해도 돼요.", "첫 방문은 아이가 좋아하는 물건을 하나 가져오면 좋아요."),
 ("N-08", "놀이방 · 병원학교", "본관 6층", "평일 10:00–17:00", "입원해도 아이는 계속 아이로 있게 돕는 간호사",
  "놀이 전문 선생님과 함께 아이가 병실 밖에서도 웃을 수 있는 시간을 만들어요. 간호사는 아이의 컨디션에 맞춰 활동 시간과 강도를 조절해요.",
  ["컨디션에 맞춰 놀이 · 수업 참여 시간을 조절해요", "수액을 달고도 안전하게 움직일 수 있도록 이동을 도와요", "학교 선생님과 수업 자료 · 출결을 이어 줘요"],
  "오늘은 그림 그릴 힘이 있어 보여요. 같이 가 볼까요?", "입원 중에도 학교 수업을 이어 갈 수 있어요. 병동 간호사에게 말씀하세요."),
]
NURSES = [
 ("P-01", "강은채", "Kang Eunchae", "간호부장", "소아응급 · 소아중환자", "간호사 22년 · 소아전문간호사", "병원에서 가장 오래 머무는 사람은 간호사예요. 아이가 이름으로 불리는 병원을 만들고 싶어요."),
 ("P-02", "서지안", "Seo Jian", "수간호사 · 소아응급실", "소아응급", "간호사 14년 · 소아응급전문간호사", "급한 순간일수록 아이 눈을 보고 천천히 말하려고 해요."),
 ("P-03", "백다온", "Baek Daon", "책임간호사 · 신생아집중치료실", "신생아", "간호사 11년 · 신생아집중치료 인증", "아기가 처음 부모님 품에 안기는 날, 저도 같이 울어요."),
 ("P-04", "한소율", "Han Soyul", "책임간호사 · 소아병동", "소아간호", "간호사 13년 · 소아간호 교육 담당", "병실이 '또 하나의 집'처럼 느껴지게 만드는 게 제 일이에요."),
 ("P-05", "장도윤", "Jang Doyun", "간호사 · 소아혈액종양병동", "소아혈액종양", "간호사 6년 · 항암화학요법 인증", "긴 치료 끝에 퇴원하는 날 병동 모두가 박수를 쳐요. 그 순간을 위해 일해요."),
 ("P-06", "임세아", "Im Sea", "간호사 · 마음건강센터", "정신건강", "간호사 5년 · 정신건강간호사", "마음이 아픈 아이에게 필요한 건 먼저 들어 주는 어른이에요."),
]
NURSE_CSS = """<style>
.cn{display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 2px 18px;scrollbar-width:none}
.cn::-webkit-scrollbar{display:none}
.cn-card{flex:0 0 min(400px,86vw);scroll-snap-align:start;border:1px solid var(--line);border-radius:24px;overflow:hidden;background:#fff;display:flex;flex-direction:column}
.cn-card .ph{height:240px;border-radius:0;position:relative}

.cn-b{padding:22px 24px 26px;display:grid;gap:14px}
.cn-top{display:flex;justify-content:space-between;align-items:center;font-size:12px;font-weight:700;color:var(--faint);letter-spacing:.06em}
.cn-fl{background:var(--brand-soft);color:var(--brand);border-radius:99px;padding:4px 11px;letter-spacing:0;font-size:12px}
.cn-card h3{font-size:22px;font-weight:700;letter-spacing:-.03em}
.cn-lead{font-size:15px;font-weight:600;color:var(--ink)}
.cn-p{font-size:14px;color:var(--sub)}
.cn-card ul{display:grid;gap:7px;font-size:14px;list-style:none;padding:0}
.cn-card li{padding-left:18px;position:relative}
.cn-card li::before{content:"";position:absolute;left:0;top:8px;width:7px;height:7px;border-radius:50%;background:var(--brand-key)}
.cn-q{background:var(--brand-soft);border-radius:14px;padding:14px 16px;font-size:14px;font-weight:600;color:var(--brand)}
.cn-q small{display:block;font-size:11px;font-weight:700;opacity:.7;margin-bottom:4px}
.cn-tip{font-size:13px;color:var(--sub)}
.cn-tip b{color:var(--ink)}
.cn-nav{display:flex;gap:8px;align-items:center}
.cn-nav button{width:42px;height:42px;border-radius:50%;border:1px solid var(--line);background:#fff;font-size:18px;cursor:pointer}
.cn-nav span{font-size:13px;color:var(--sub);min-width:54px;text-align:center}
.nurse{display:flex;gap:16px;align-items:flex-start}
.nurse .mono.sm{flex:0 0 64px;width:64px;height:64px}
.nurse b{font-size:18px}
.nurse small{display:block;color:var(--sub);font-size:13px;margin-top:2px}
.nurse p{font-size:14px;margin-top:8px}
.xdl{display:grid;gap:10px;margin:2px 0}
.xdl dt{font-size:12px;font-weight:700;color:var(--brand)}
.xdl dd{font-size:14px;color:var(--ink);margin:2px 0 0}
</style>"""
cards = ""
for i, (sl, nm, fl, hr, lead, p, ul, q, tip) in enumerate(NURSE_PLACES, 1):
    lis = "".join(f"<li>{x}</li>" for x in ul)
    cards += (f'<article class="cn-card"><div class="ph" data-slot="{sl}"></div><div class="cn-b">'
              f'<div class="cn-top"><span>{i:02d} / {len(NURSE_PLACES):02d}</span><span class="cn-fl">{fl}</span></div>'
              f'<h3>{nm}</h3><p class="cn-lead">{lead}</p><p class="cn-p">{p}</p>'
              f'<div><small style="font-weight:700;color:var(--faint)">이런 일을 해요</small><ul style="margin-top:8px">{lis}</ul></div>'
              f'<div class="cn-q"><small>간호사 한마디</small>“{q}”</div>'
              f'<p class="cn-tip"><b>운영</b> {hr}<br><b>보호자께</b> {tip}</p></div></article>')
nurse_cards = "".join(
    f'<div class="card nurse"><span class="mono sm" aria-hidden="true" data-slot="{sl}">{ini(en)}</span><div><b>{nm} {role.split(" · ")[0]}</b><small>{role} · {care}</small><small>{career}</small><p>“{say}”</p></div></div>'
    for sl, nm, en, role, care, career, say in NURSES)
promise = [("이름으로 불러요", "처음 만나는 순간부터 아이를 이름으로 부르고, 눈높이로 앉아 말해요. 낯선 병원이 조금이라도 덜 무섭도록, 간호사가 먼저 다가가요."),
           ("먼저 설명해요", "주사 · 검사 · 약 모두 하기 전에 아이 나이에 맞는 말과 그림으로 설명해요. 보호자께도 지금 왜 하는지를 짧게 풀어서 알려 드려요."),
           ("아픔을 숫자로 물어요", "아이가 아프다는 말을 못 하더라도 얼굴 그림 척도와 행동 관찰로 통증을 살펴요. 약은 필요한 만큼만, 제때 드려요."),
           ("보호자도 돌봐요", "아이 곁을 지키는 보호자도 지쳐요. 식사 · 쉴 곳 · 교육 · 심리 지원까지 간호사가 챙기고, 필요하면 사회복지팀과 연결해요.")]
svc = [("입원 첫날 면담", "알레르기 · 복용약 · 아이가 좋아하는 것과 무서워하는 것을 함께 정리해 병동 전체가 공유해요. 낯선 병실에서도 아이가 편한 자세로 잠들 수 있게 침구와 조명을 맞춰요."),
       ("통증 관리", "나이에 맞는 통증 척도를 쓰고, 약과 비약물 방법(안아 주기 · 호흡 · 놀이)을 함께 써요. 수술 후에는 4시간 간격으로 통증을 다시 확인해요."),
       ("놀이 간호", "주사나 검사 전에 인형으로 먼저 해 보는 시간을 가져요. 아이가 스스로 선택할 수 있는 작은 순서(팔 · 손가락 고르기)를 만들어 줘요."),
       ("보호자 교육", "약 먹이기 · 체온 재기 · 상처 소독 · 흡입기 사용법을 아이 앞에서 한 번, 보호자께 따로 또 한 번 천천히 알려 드려요."),
       ("퇴원 교육", "퇴원 전날부터 약 · 식사 · 학교 복귀 시기 · 응급 상황 기준을 글로 정리해 드리고, 일주일 안에 간호사가 안부 전화를 드려요."),
       ("야간 라운딩", "밤에도 간호사가 병실을 돌며 호흡 · 체온 · 수액 속도를 확인해요. 깊이 잠든 아이를 깨우지 않게 불을 켜지 않고 확인할 때가 많아요.")]
flow = [("07:00 아침 확인", "체온 · 맥박 · 호흡을 재고, 밤사이 잠을 어떻게 잤는지 묻고 기록해요."), ("09:00 약과 치료", "처방된 약과 수액을 확인하고 투여해요. 아이가 거부하면 먼저 이유를 물어봐요."),
        ("12:00 점심과 놀이", "식사를 돕고 컨디션이 좋으면 놀이방 · 병원학교로 안내해요."), ("15:00 보호자 면담", "의료진 회진 내용을 다시 풀어서 설명하고 궁금한 점을 받아요."),
        ("19:00 저녁 인계", "낮 근무 간호사와 밤 근무 간호사가 병실에서 아이 앞에서 직접 인계해요."), ("22:00 밤 라운딩", "불을 켜지 않고 호흡과 수액을 확인하고, 필요하면 아이 곁에 잠시 머물러요.")]
nbody = f"""
<section class="blk">
  <div class="grid2" style="align-items:center">
    <div>
      <span class="no">① 간호부 소개</span>
      <h2 style="font-size:28px;font-weight:700;letter-spacing:-.03em">아이 곁에서 가장 오래 머무는 사람들</h2>
      <p style="margin-top:12px;color:var(--sub)">새봄대학교병원 간호부는 신생아부터 청소년까지, 응급실에서 병동 · 외래 · 수술실 · 마음건강센터 곳곳에서 아이와 보호자를 만나요. 소아 전문 교육을 받은 간호사가 아이의 하루를 같이 보내요.</p>
      <p style="margin-top:10px;color:var(--sub)">의사는 진단하고 치료를 정하지만, 아이의 하루를 함께 보내는 건 간호사예요. 그래서 우리는 간호를 “아이가 무섭지 않게 병원을 지나가도록 돕는 일”이라고 정의해요.</p>
      <div class="btns" style="margin-top:24px"><a class="btn pri" href="#places">장소별 간호 보기</a><a class="btn" href="#nurses">간호사 소개</a><a class="btn" href="careers.html">간호사 채용</a></div>
    </div>
    <div class="ph" data-slot="N-00" style="height:320px;border-radius:var(--r)"></div>
  </div>
</section>
{blk("② 간호 약속", "간호사가 지키는 네 가지 약속", '<div class="grid2">' + "".join(card(t, d, small=f"약속 {i}") for i, (t, d) in enumerate(promise, 1)) + '</div>', "어느 장소에서든 똑같이 지켜요.")}
<section class="blk" id="places"><div class="blk-h"><div><span class="no">③ 장소별 간호</span><h2>간호사가 있는 곳, 한 장씩 넘겨 보세요</h2><p>카드를 옆으로 밀어 8곳을 차례로 만나 보세요. 누가 어떤 일을 하는지, 보호자가 알아 두면 좋은 점까지 담았어요.</p></div><div class="cn-nav"><button type="button" id="cnPrev" aria-label="이전">‹</button><span id="cnCnt">1 / {len(NURSE_PLACES)}</span><button type="button" id="cnNext" aria-label="다음">›</button></div></div><div class="cn" id="cn">{cards}</div></section>
<section class="blk" id="nurses"><div class="blk-h"><div><span class="no">④ 간호사 소개</span><h2>이 병원의 간호사들</h2><p>아이와 보호자가 가장 자주 만나는 얼굴이에요.</p></div></div><div class="grid2">{nurse_cards}</div></section>
{blk("⑤ 간호 서비스", "간호사가 해 주는 일", '<div class="grid3">' + "".join(card(t, d) for t, d in svc) + '</div>', "입원과 외래에서 모두 받을 수 있어요.")}
{blk("⑥ 병동의 하루", "소아병동의 하루는 이렇게 흘러가요", '<div class="grid3">' + "".join(card(t, d) for t, d in flow) + '</div>', "시간은 병동 사정에 따라 조금씩 달라질 수 있어요.")}
<section class="blk"><div class="blk-h"><div><span class="no">⑦ 함께 일해요</span><h2>간호부 문의와 채용</h2></div></div><div class="grid2"><a class="card" href="careers.html"><b>소아 전문 간호사를 찾아요</b><p style="font-size:14px;color:var(--sub);margin-top:6px">신규 간호사 교육 프로그램과 소아 전문간호사 과정 지원 제도를 안내해요.</p></a><a class="card" href="tel:15000000"><b>간호부 대표 문의 1500-0000</b><p style="font-size:14px;color:var(--sub);margin-top:6px">병동 · 면회 · 입원 준비에 대한 문의는 대표전화에서 간호부로 연결해 드려요.</p></a></div></section>
"""
njs = """<script>(function(){var c=document.getElementById('cn');if(!c)return;var cards=c.children,n=cards.length,cnt=document.getElementById('cnCnt');function w(){return cards[0].getBoundingClientRect().width+18}
function upd(){var i=Math.round(c.scrollLeft/w());cnt.textContent=(Math.min(i,n-1)+1)+' / '+n}
c.addEventListener('scroll',upd);document.getElementById('cnPrev').onclick=function(){c.scrollBy({left:-w(),behavior:'smooth'})};document.getElementById('cnNext').onclick=function(){c.scrollBy({left:w(),behavior:'smooth'})}})();</script>"""
make("dept-nursing.html", "간호부", "진료과·센터", ["진료과·센터", "간호부"], "Nursing", "간호부",
     "아이가 병원에서 가장 먼저 만나고 가장 오래 곁에 있는 사람들이에요.", DEPT_LNB, "간호부", nbody, script=njs, extra_css=NURSE_CSS)

import subprocess, sys
subprocess.run([sys.executable, os.path.join(HERE, "apply_slots.py")], check=True)
