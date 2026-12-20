# 직업 인터뷰 페이지 만들기. 실행: python3 tools/build_interview.py
# 내용은 interview_data.py, 모양은 css/interview.css. 머리글·바닥글은 careers.html에서 가져와요.
# 사진 자리는 빈 <div data-slot="IV-xx" class="ph ..."></div> 로 두고, 사진이 이미 들어간 자리(images/photos/IV-xx.webp)는 사진으로 채워요.
import os, re, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from interview_data import PEOPLE

TPL = open(os.path.join(ROOT, "careers.html"), encoding="utf-8").read()
HEAD_END = TPL.index("<div class=\"sub-top\">")
FOOT_START = TPL.index("<footer>")
SCRIPT_START = TPL.index("<script>", FOOT_START)
HEAD = TPL[:HEAD_END].replace('<link rel="stylesheet" href="css/sub.css">', '<link rel="stylesheet" href="css/sub.css">\n<link rel="stylesheet" href="css/interview.css">')
FOOT = TPL[FOOT_START:SCRIPT_START]
LNB = [("인사말 · 비전", "greeting.html"), ("대학과 의료재단", "structure.html"), ("온마루 그룹", "group.html"),
       ("연구 · 임상시험", "research.html"), ("교육", "education.html"), ("소식 · 공지", "news.html"),
       ("후원 · 자원봉사", "give.html"), ("직업 인터뷰", "interview.html"), ("채용", "careers.html")]
e = html.escape

def ph(code, cls="", alt="", lazy=True):
    p = os.path.join(ROOT, "images", "photos", code + ".webp")
    if os.path.exists(p):
        return f'<div data-slot="{code}" class="ph ill {cls}"><img src="images/photos/{code}.webp" alt="{e(alt)}" loading="{'lazy' if lazy else 'eager'}"></div>'
    return f'<div data-slot="{code}" class="ph {cls}" role="img" aria-label="{e(alt)}"></div>'

def page(fname, title, crumb_last, en, h1, lead, body, crumbs_mid=True, script=""):
    lnb = "".join(f'<a href="{h}"{" class=\"on\"" if h == "interview.html" else ""}>{t}</a>' for t, h in LNB)
    crumb = '<a href="index.html">홈</a><a href="greeting.html">새봄 소개</a>'
    if fname != "interview.html": crumb += '<a href="interview.html">직업 인터뷰</a>'
    crumb += f"<span>{crumb_last}</span>"
    top = f"""<div class="sub-top"><div class="wrap">
  <nav class="crumb" aria-label="현재 위치">{crumb}</nav>
  <div class="en">{en}</div>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
  <nav class="lnb" aria-label="하위 메뉴">{lnb}</nav>
</div></div>
<main class="page"><div class="wrap">
"""
    head = re.sub(r"<title>.*?</title>", f"<title>{title} | 새봄대학교병원</title>", HEAD)
    out = head + top + body + "\n</div></main>\n" + FOOT + script + "</body>\n</html>\n"
    open(os.path.join(ROOT, fname), "w", encoding="utf-8").write(out)
    print("wrote", fname)

def detail(p, other):
    facts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in p["facts"])
    s = f"""<section class="iv-hero">
  <div>
    <span class="iv-tag">People of Saebom</span><span class="iv-job">{p['job']}</span>
    <h2 class="iv-head">{p['headline']}</h2>
    <div class="iv-name"><b>{p['name']}</b>{p['title']}<small>{p['role']}</small></div>
    <dl class="iv-facts">{facts}</dl>
  </div>
  {ph(p['hero'], 'iv-photo', p['name'] + ' ' + p['title'] + ' 인터뷰 대표 사진')}
</section>
<section class="iv-intro">{''.join(f'<p>{x}</p>' for x in p['intro'])}</section>
<nav class="iv-toc" aria-label="이 인터뷰의 질문"><b>이 인터뷰에서 나눈 질문</b><ol>{''.join(f'<li><a href="#q{i+1}">{qa["q"]}</a></li>' for i, qa in enumerate(p['qa']))}</ol></nav>
"""
    for i, qa in enumerate(p["qa"]):
        s += f'<section class="iv-qa" id="q{i+1}"><div class="iv-q"><span>Q{i+1}</span><h3>{qa["q"]}</h3></div><div class="iv-a">'
        s += "".join(f"<p>{x}</p>" for x in qa["a"])
        if qa.get("quote"): s += f'<blockquote class="iv-quote">{qa["quote"]}</blockquote>'
        if qa.get("photo"):
            code, ratio, cap = qa["photo"]
            s += f'<figure class="iv-fig {"w169" if ratio == "16:9" else "w32"}">{ph(code, "", cap)}<figcaption>{cap}</figcaption></figure>'
        s += "</div></section>\n"
    if p.get("day_cards"):
        n = len(p["day_cards"])
        cards = "".join(f'''<article class="cn-card">{ph(c["code"], "", c["scene"], lazy=False)}<div class="cn-b"><div class="cn-top"><span>{i+1:02d} / {n:02d}</span><span class="cn-fl">{c["place"]}</span></div><div class="cn-time">{c["time"]}</div><h3>{c["title"]}</h3><p class="cn-lead">{c["lead"]}</p><p class="cn-p">{c["desc"]}</p><div><small class="cn-k">이때 꼭 보는 것</small><ul>{"".join(f"<li>{x}</li>" for x in c["points"])}</ul></div><div class="cn-q"><small>{p.get("day_quote_label", "한마디")}</small>“{c["quote"]}”</div></div></article>''' for i, c in enumerate(p["day_cards"]))
        s += f"""<section class="iv-sec iv-daycn"><div class="iv-dh"><div><h2>{p['name']} {p['title']}의 하루</h2><p class="iv-sub">{p['day_note']}</p></div><div class="cn-nav"><button type="button" id="cnPrev" aria-label="이전">‹</button><span id="cnCnt">1 / {n}</span><button type="button" id="cnNext" aria-label="다음">›</button></div></div>
<div class="cn" id="cn">{cards}</div></section>
"""
    else:
        s += f"""<section class="iv-sec"><h2>{p['name']} {p['title']}의 하루</h2><p class="iv-sub">{'월요일, 진료가 있는 날을 기준으로 적었어요.' if p['key'] == 'lee' else '낮 근무(데이) 날을 기준으로 적었어요. 이브닝과 나이트 근무는 시간이 달라요.'}</p>
<ol class="iv-day">{''.join(f'<li><time>{t}</time><b>{h}</b><p>{d}</p></li>' for t, h, d in p['day'])}</ol></section>
"""
    s += f"""<section class="iv-sec"><h2>동료가 말하는 {p['name']}</h2><p class="iv-sub">가까이에서 함께 일하는 두 사람에게 물었어요.</p>
<div class="iv-col">{''.join(f'<a href="{h}"><p>{t}</p><b>{n}</b><small>{r}</small></a>' for n, r, t, h in p['colleagues'])}</div></section>
<section class="iv-close"><h2>{p['closing'][0]}</h2>{''.join(f'<p>{x}</p>' for x in p['closing'][1])}
<div class="iv-links">{''.join(f'<a href="{h}">{t}<span aria-hidden="true">→</span></a>' for t, h in p['links'])}</div></section>
<p class="iv-note">인터뷰는 2026년 12월에 진행했어요. 아이와 가족을 알아볼 수 없도록 이야기 속 일부 내용은 바꿨어요.</p>
<a class="iv-next" href="{other['file']}"><div class="iv-thumb"><img src="images/photos/{LIST_CODE[other['key']]}.webp" alt="{other['name']} {other['title']}" loading="lazy"></div><div><small>다음 인터뷰 · {other['job']}</small><h3>{other['headline']}</h3><p>{other['name']} {other['title']} · {other['role']}</p></div></a>
"""
    page(p["file"], f"{p['name']} {p['title']} 인터뷰", f"{p['name']} {p['title']}", "Interview", f"{p['name']} {p['title']} 인터뷰",
         p["card_lead"], s, script=CN_JS if p.get("day_cards") else "")

# 하루 카드뉴스: 간호부 '장소별 간호'와 같은 동작 (2초마다 넘김, 마우스·손가락을 올리면 멈춤, 마지막 다음 처음으로)
CN_JS = """<script>
(function(){var c=document.getElementById('cn');if(!c)return;var cards=c.querySelectorAll('.cn-card'),n=cards.length,cnt=document.getElementById('cnCnt'),i=0,t=null,hold=false,st;
function pos(k){return cards[k].offsetLeft-cards[0].offsetLeft}
function show(){cnt.textContent=(i+1)+' / '+n}
function go(k){i=(k+n)%n;c.scrollTo({left:pos(i),behavior:'smooth'});show()}
function upd(){var s=c.scrollLeft,b=0,d=1e9;for(var k=0;k<n;k++){var x=Math.abs(pos(k)-s);if(x<d){d=x;b=k}}i=b;show()}
function restart(){clearInterval(t);t=setInterval(function(){if(!hold&&!document.hidden)go(i+1)},2000)}
c.addEventListener('scroll',function(){clearTimeout(st);st=setTimeout(upd,120)});
document.getElementById('cnPrev').onclick=function(){go(i-1);restart()};document.getElementById('cnNext').onclick=function(){go(i+1);restart()};
c.addEventListener('mouseenter',function(){hold=true});c.addEventListener('mouseleave',function(){hold=false;restart()});
c.addEventListener('touchstart',function(){hold=true},{passive:true});c.addEventListener('touchend',function(){hold=false;restart()},{passive:true});
show();restart()})();
</script>
"""

LIST_CODE = {"lee": "IV-05", "jang": "IV-16"}

def listing():
    cards = "".join(f"""<a class="iv-card" href="{p['file']}">{ph(LIST_CODE[p['key']], '', p['name'] + ' ' + p['title'])}<div class="iv-cb"><span class="iv-job" style="margin:0;align-self:flex-start">{p['job']}</span><h3>“{p['headline']}”</h3><div class="who"><b>{p['name']}</b>{p['title']}<small>{p['role']}</small></div><p>{p['card_lead']}</p><span class="go">인터뷰 읽기 →</span></div></a>""" for p in PEOPLE)
    topics = [("하루", "출근해서 퇴근할 때까지 시간대별로 무슨 일을 하는지 적었어요. 공고에 적힌 업무가 실제로 어떤 하루가 되는지 볼 수 있어요."),
              ("기억에 남는 아이", "일하면서 가장 오래 마음에 남은 순간을 물었어요. 아이를 알아볼 수 없도록 일부 내용은 바꿨어요."),
              ("일하는 방식", "아이를 지키기 위해 각자 꼭 지키는 습관과 방법이에요. 기록, 확인, 기다림처럼 작지만 중요한 것들이에요."),
              ("함께 일하는 사람", "한 아이를 함께 보는 동료들 이야기예요. 인터뷰 끝에는 가까운 동료가 본 두 사람의 모습도 담았어요."),
              ("힘든 순간", "좋은 일만 있는 곳은 아니에요. 어려운 날을 어떻게 지나는지, 병원은 어떻게 돕는지 솔직하게 물었어요."),
              ("함께하고 싶은 사람", "새봄에서 일하고 싶은 분들에게 전하는 말이에요. 어떤 사람과 일하고 싶은지 두 사람의 기준을 들었어요.")]
    tp = "".join(f'<div class="card"><b style="display:block">{a}</b><p style="margin-top:8px;font-size:14px;color:var(--sub);line-height:1.75">{b}</p></div>' for a, b in topics)
    body = f"""<section class="blk">
  <div class="blk-h"><div><span class="no">① 사람 이야기</span><h2>아이 곁에서 일하는 사람들</h2><p>공고에는 다 담기지 않는 하루를, 그 일을 하는 사람에게 직접 들었어요.</p></div></div>
  <div class="ab-prose" style="max-width:820px">
    <p>새봄대학교병원에는 진료실에서 아이의 말을 기다리는 의사도, 밤새 병동을 돌며 아이의 숨소리를 확인하는 간호사도 있어요. 하는 일은 달라도 모두 같은 아이의 하루를 함께 만들어요.</p>
    <p>직업 인터뷰는 새봄에서 일하는 사람이 어떤 하루를 보내는지, 무엇을 지키며 일하는지 보여 드리려고 만들었어요. 새봄에서 일하고 싶은 분에게는 미리 보는 일터가 되고, 보호자에게는 아이를 맡기는 사람들을 알아 가는 창이 되면 좋겠어요.</p>
  </div>
</section>
<section class="blk">
  <div class="blk-h"><div><span class="no">② 인터뷰</span><h2>이번에 만난 두 사람</h2><p>2026년 12월, 교수 한 분과 간호사 한 분을 만났어요. 카드를 누르면 인터뷰 전문을 읽을 수 있어요.</p></div></div>
  <div class="iv-list">{cards}</div>
</section>
<section class="blk">
  <div class="blk-h"><div><span class="no">③ 질문 구성</span><h2>이런 이야기를 나눴어요</h2><p>두 인터뷰는 같은 뼈대로 질문했어요. 직군이 달라도 비교하며 읽을 수 있어요.</p></div></div>
  <div class="grid3">{tp}</div>
</section>
<section class="blk">
  <div class="blk-h"><div><span class="no">④ 함께 일하기</span><h2>이 이야기 속 동료가 되고 싶다면</h2><p>지금 모집 중인 공고와 입사 뒤 첫해 과정은 채용 페이지에서 볼 수 있어요.</p></div></div>
  <div class="grid2">
    <a class="card" href="careers.html"><b>채용 공고 보기</b><p style="font-size:14px;color:var(--sub);margin-top:6px;line-height:1.75">의사직, 간호직, 보건직, 행정직, 연구직 공고를 직군별로 모아 두었어요. 공고마다 맡게 될 일을 두 줄로 정리했어요.</p></a>
    <a class="card" href="dept-nursing.html"><b>간호부 소개</b><p style="font-size:14px;color:var(--sub);margin-top:6px;line-height:1.75">장소별로 간호사가 하는 일과 간호부 선생님들을 소개해요. 장도윤 간호사가 일하는 7층 소아혈액종양병동도 있어요.</p></a>
  </div>
</section>"""
    page("interview.html", "직업 인터뷰", "직업 인터뷰", "People of Saebom", "직업 인터뷰",
         "새봄대학교병원에서 일하는 사람들의 하루와 마음을 직접 들었어요. 어떤 일을 하는지, 무엇을 지키며 일하는지, 어떤 동료를 기다리는지 담았어요.", body)

listing()
detail(PEOPLE[0], PEOPLE[1]); detail(PEOPLE[1], PEOPLE[0])
