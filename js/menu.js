/* 새봄대학교병원 메뉴 (tools/build_sub.py가 만들어요. 직접 고치지 말고 build_sub.py의 메뉴 목록을 고쳐 주세요) */
(function(){
var M=[{"t": "진료 안내", "h": "first-visit.html", "c": [["진료예약", "#"], ["처음 오셨나요", "first-visit.html"], ["진료시간표", "#"], ["소아응급실", "index.html#er"], ["입원 · 퇴원", "#"], ["진료비 · 서류", "#"], ["오시는 길", "#"]]}, {"t": "진료과·센터", "h": "dept.html", "c": [["소아청소년과", "#"], ["소아외과계", "#"], ["소아청소년정신과", "dept.html"], ["진료지원과", "#"], ["전문센터", "#"], ["질환·증상으로 찾기", "diseases.html"]]}, {"t": "의료진", "h": "doctor.html", "c": [["의료진 찾기", "#"], ["진료과별 의료진", "#"], ["진료시간표", "#"], ["칭찬합니다", "#"], ["이서하 교수", "doctor.html"], ["윤서준 교수", "doctor-yoon.html"], ["오세린 교수", "doctor-oh.html"]]}, {"t": "보호자 안내", "h": "prepare.html", "c": [["처음 오셨나요", "first-visit.html"], ["진료 준비 가이드", "prepare.html"], ["입원 생활", "#"], ["편의시설", "#"], ["보호자 지원", "#"], ["자주 묻는 질문", "#"]]}, {"t": "아이와 함께", "h": "tour.html", "c": [["병원 미리 보기", "tour.html"], ["그림책 · 영상", "books.html"], ["10대 공간", "teens.html"], ["병원학교", "school.html"]]}, {"t": "건강정보", "h": "diseases.html", "c": [["질환백과", "diseases.html"], ["성장 · 발달", "growth.html"], ["예방접종", "vaccines.html"], ["응급 상황 대처", "emergency.html"], ["마음건강 자료", "mind.html"], ["건강 영상", "videos.html"], ["보호자 칼럼", "column.html"]]}, {"t": "새봄 소개", "h": "greeting.html", "c": [["인사말 · 비전", "greeting.html"], ["대학과 의료재단", "structure.html"], ["온마루 그룹", "group.html"], ["연구 · 임상시험", "research.html"], ["교육", "education.html"], ["소식 · 공지", "news.html"], ["후원 · 자원봉사", "give.html"], ["채용", "careers.html"]]}];
var css="\
.mm-drop{position:absolute;left:0;right:0;top:100%;background:#fff;border-bottom:1px solid var(--line,#e5e7ea);box-shadow:0 10px 24px rgba(0,0,0,.06);display:none}\
.mm-drop.on{display:block}\
.mm-drop .in{max-width:var(--max,1240px);margin:0 auto;padding:22px 32px 26px;display:flex;align-items:flex-start;gap:40px}\
.mm-drop .ttl{font-family:var(--title,inherit);font-size:22px;min-width:150px}\
.mm-drop ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(150px,auto));gap:10px 32px}\
.mm-drop a,.mm-full a{color:var(--ink,#1b1d1f);font-size:15px;font-weight:500}\
.mm-drop a:hover,.mm-full a:hover{color:var(--brand,#2B7470);text-decoration:underline}\
.mm-soon{color:#a3a8ae;font-size:15px}.mm-soon em{font-style:normal;font-size:11px;margin-left:6px;border:1px solid #d5d8dc;border-radius:99px;padding:1px 6px}\
.mm-full{position:fixed;inset:0;z-index:200;background:#fff;overflow:auto;display:none}\
.mm-full.on{display:block}\
.mm-full .top{display:flex;justify-content:space-between;align-items:center;max-width:var(--max,1240px);margin:0 auto;padding:22px 32px}\
.mm-full .top b{font-family:var(--title,inherit);font-size:24px;font-weight:400}\
.mm-full .x{width:42px;height:42px;border-radius:50%;border:1px solid var(--line,#e5e7ea);background:#fff;font-size:22px;line-height:1;cursor:pointer}\
.mm-full .grid{max-width:var(--max,1240px);margin:0 auto;padding:8px 32px 60px;display:grid;grid-template-columns:repeat(4,1fr);gap:36px 28px}\
.mm-full section{padding:0!important;margin:0;background:none}.mm-full h3{font-size:17px;font-weight:700;padding-bottom:10px;margin-bottom:10px;border-bottom:2px solid var(--brand-key,#8FCFCB)}\
.mm-full h3 a{font-size:17px;font-weight:700}\
.mm-full ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}\
.lnb .soon{color:#a3a8ae;cursor:default}\
@media (max-width:900px){.mm-drop{display:none!important}.mm-full .grid{grid-template-columns:1fr 1fr;gap:28px 20px;padding:4px 20px 100px}.mm-full .top{padding:18px 20px}}\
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
