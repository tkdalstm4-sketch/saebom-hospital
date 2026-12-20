/* 새봄대학교병원 메뉴 · 검색 · 글자 크기 (tools/build_menu.py가 만들어요. 메뉴는 tools/site_data.py에서 고쳐요) */
(function(){
var M=[{"t": "진료 안내", "h": "first-visit.html", "c": [["진료예약", "reserve.html"], ["처음 오셨나요", "first-visit.html"], ["진료시간표", "schedule.html"], ["소아응급실", "er.html"], ["입원 · 퇴원", "admission.html"], ["진료비 · 서류", "fees.html"], ["오시는 길", "directions.html"]]}, {"t": "진료과·센터", "h": "dept-ped.html", "c": [["소아청소년과", "dept-ped.html"], ["소아외과계", "dept-surg.html"], ["소아청소년정신과", "dept.html"], ["진료지원과", "dept-support.html"], ["전문센터", "centers.html"], ["질환·증상으로 찾기", "diseases.html"]]}, {"t": "의료진", "h": "doctor-find.html", "c": [["의료진 찾기", "doctor-find.html"], ["진료과별 의료진", "doctor-dept.html"], ["진료시간표", "schedule.html"], ["칭찬합니다", "praise.html"]]}, {"t": "보호자 안내", "h": "prepare.html", "c": [["처음 오셨나요", "first-visit.html"], ["진료 준비 가이드", "prepare.html"], ["입원 생활", "stay.html"], ["편의시설", "facilities.html"], ["보호자 지원", "support.html"], ["자주 묻는 질문", "faq.html"]]}, {"t": "아이와 함께", "h": "tour.html", "c": [["병원 미리 보기", "tour.html"], ["그림책 · 영상", "books.html"], ["10대 공간", "teens.html"], ["병원학교", "school.html"]]}, {"t": "건강정보", "h": "diseases.html", "c": [["질환백과", "diseases.html"], ["성장 · 발달", "growth.html"], ["예방접종", "vaccines.html"], ["응급 상황 대처", "emergency.html"], ["마음건강 자료", "mind.html"], ["건강 영상", "videos.html"], ["보호자 칼럼", "column.html"]]}, {"t": "새봄 소개", "h": "greeting.html", "c": [["인사말 · 비전", "greeting.html"], ["대학과 의료재단", "structure.html"], ["온마루 그룹", "group.html"], ["연구 · 임상시험", "research.html"], ["교육", "education.html"], ["소식 · 공지", "news.html"], ["후원 · 자원봉사", "give.html"], ["채용", "careers.html"]]}];
var S=[["진료예약", "reserve.html", "진료 안내"], ["처음 오셨나요", "first-visit.html", "진료 안내"], ["진료시간표", "schedule.html", "진료 안내"], ["소아응급실", "er.html", "진료 안내"], ["입원 · 퇴원", "admission.html", "진료 안내"], ["진료비 · 서류", "fees.html", "진료 안내"], ["오시는 길", "directions.html", "진료 안내"], ["소아청소년과", "dept-ped.html", "진료과·센터"], ["소아외과계", "dept-surg.html", "진료과·센터"], ["소아청소년정신과", "dept.html", "진료과·센터"], ["진료지원과", "dept-support.html", "진료과·센터"], ["전문센터", "centers.html", "진료과·센터"], ["질환·증상으로 찾기", "diseases.html", "진료과·센터"], ["의료진 찾기", "doctor-find.html", "의료진"], ["진료과별 의료진", "doctor-dept.html", "의료진"], ["칭찬합니다", "praise.html", "의료진"], ["진료 준비 가이드", "prepare.html", "보호자 안내"], ["입원 생활", "stay.html", "보호자 안내"], ["편의시설", "facilities.html", "보호자 안내"], ["보호자 지원", "support.html", "보호자 안내"], ["자주 묻는 질문", "faq.html", "보호자 안내"], ["병원 미리 보기", "tour.html", "아이와 함께"], ["그림책 · 영상", "books.html", "아이와 함께"], ["10대 공간", "teens.html", "아이와 함께"], ["병원학교", "school.html", "아이와 함께"], ["질환백과", "diseases.html", "건강정보"], ["성장 · 발달", "growth.html", "건강정보"], ["예방접종", "vaccines.html", "건강정보"], ["응급 상황 대처", "emergency.html", "건강정보"], ["마음건강 자료", "mind.html", "건강정보"], ["건강 영상", "videos.html", "건강정보"], ["보호자 칼럼", "column.html", "건강정보"], ["인사말 · 비전", "greeting.html", "새봄 소개"], ["대학과 의료재단", "structure.html", "새봄 소개"], ["온마루 그룹", "group.html", "새봄 소개"], ["연구 · 임상시험", "research.html", "새봄 소개"], ["교육", "education.html", "새봄 소개"], ["소식 · 공지", "news.html", "새봄 소개"], ["후원 · 자원봉사", "give.html", "새봄 소개"], ["채용", "careers.html", "새봄 소개"], ["이서하 교수", "doctor.html", "소아청소년정신과 마음건강센터 불안 우울 ADHD 학교 적응 어려움 몸이 아픈 아이의 마음 돌봄"], ["윤서준 교수", "doctor-yoon.html", "소아심장 소아심장센터 선천성 심장병 심잡음 부정맥"], ["오세린 교수", "doctor-oh.html", "소아신경 · 발달 발달센터 발달 지연 언어 지연 열성경련 두통"], ["정민혁 부교수", "doctor-jung.html", "소아청소년정신과 마음건강센터 틱 장애 ADHD 학교 적응 어려움 자폐 스펙트럼"], ["한지우 부교수", "doctor-han.html", "소아청소년정신과 마음건강센터 불안 우울 수면 문제 청소년 정서 어려움"], ["김도현 교수", "doctor-kim.html", "소아응급 소아응급의료센터 소아 발열 경련 호흡곤란 탈수"], ["박하윤 부교수", "doctor-park.html", "소아신경 · 수면 발달센터 수면 문제 두통 틱 성장 · 발달 상담"], ["최재원 교수", "doctor-choi.html", "소아외과 소아외과 · 당일수술센터 탈장 충수염 선천성 기형 소아 종양 수술"], ["강예린 교수", "doctor-kang.html", "신생아 신생아집중치료센터 미숙아 신생아 황달 신생아 호흡 문제 장기 발달 추적"], ["문태양 부교수", "doctor-moon.html", "소아소화기 · 영양 소아소화기클리닉 복통 변비 설사 소아 비만 영양 상담"], ["배소율 교수", "doctor-bae.html", "소아호흡기 · 알레르기 알레르기클리닉 천식 아토피 알레르기 비염 만성 기침"], ["신하람 조교수", "doctor-shin.html", "소아내분비 · 성장 성장클리닉 저신장 성조숙증 소아 당뇨 갑상선 질환"], ["류지안 부교수", "doctor-ryu.html", "소아신장 소아신장클리닉 요로감염 신증후군 혈뇨 · 단백뇨 야뇨증"], ["조현우 교수", "doctor-jo.html", "소아혈액종양 소아암 · 혈액센터 빈혈 백혈병 소아 암 조혈모세포 이식"], ["장민서 조교수", "doctor-jang.html", "소아감염 소아감염클리닉 예방접종 반복 발열 소아 감염병 면역 상담"], ["홍지호 부교수", "doctor-hong.html", "소아정형외과 소아정형외과클리닉 골절 척추 측만증 발 · 고관절 이상 성장판 손상"], ["안도윤 조교수", "doctor-ahn.html", "소아비뇨의학과 소아비뇨클리닉 야뇨증 요로 기형 고환 이상 포경"], ["권나윤 교수", "doctor-kwon.html", "소아신경외과 소아신경외과클리닉 두부 외상 수두증 뇌종양 두개골 변형"], ["전해인 부교수", "doctor-jeon.html", "소아이비인후과 소아이비인후과클리닉 중이염 편도 · 아데노이드 코골이 선천성 난청"], ["유시온 조교수", "doctor-yu.html", "소아안과 소아안과클리닉 사시 약시 굴절 이상 눈물길 막힘"], ["서아린 부교수", "doctor-seo.html", "소아영상의학 소아영상의학과 소아 초음파 소아 CT · MRI 진정 없는 검사"], ["노승우 교수", "doctor-noh.html", "소아마취통증 소아마취통증의학과 소아 마취 수술 전 평가 수술 후 통증 관리"], ["하은채 조교수", "doctor-ha.html", "소아재활의학 소아재활센터 뇌성마비 발달성 협응 장애 수술 후 재활 언어 · 연하 재활"], ["진료협력", "referral.html", "의뢰 회송"], ["내 아이 차트", "mychart.html", "차트 결과 기록"], ["개인정보 처리방침", "privacy.html", ""], ["환자 권리와 의무", "rights.html", ""], ["웹 접근성", "accessibility.html", ""], ["소아응급실 24시간", "er.html", "응급 119 열 경련"]];
var css="\
.mm-drop{position:absolute;left:0;right:0;top:100%;background:#fff;border-bottom:1px solid var(--line,#e5e7ea);box-shadow:0 10px 24px rgba(0,0,0,.06);display:none;font-family:\"Pretendard Variable\",Pretendard,-apple-system,\"Apple SD Gothic Neo\",\"Noto Sans KR\",sans-serif}\
.mm-drop.on{display:block}\
.mm-drop .in{max-width:var(--max,1240px);margin:0 auto;padding:26px 32px 30px;display:flex;align-items:flex-start;gap:48px}\
.mm-drop .ttl{font-size:18px;font-weight:700;letter-spacing:-.02em;min-width:150px;padding-top:2px;color:var(--ink,#1b1d1f)}\
.mm-drop ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(150px,auto));gap:12px 36px}\
.mm-drop a,.mm-full a{color:var(--ink,#1b1d1f);font-size:15px;font-weight:500;letter-spacing:-.01em;line-height:1.5}\
.mm-drop a:hover,.mm-full a:hover{color:var(--brand,#2B7470);text-decoration:underline;text-underline-offset:4px}\
.mm-full{position:fixed;inset:0;z-index:200;background:#fff;overflow:auto;display:none;font-family:\"Pretendard Variable\",Pretendard,-apple-system,\"Apple SD Gothic Neo\",\"Noto Sans KR\",sans-serif}\
.mm-full.on{display:block}\
.mm-full .top{display:flex;justify-content:space-between;align-items:center;max-width:var(--max,1240px);margin:0 auto;padding:22px 32px}\
.mm-full .top b{font-size:22px;font-weight:700}\
.mm-full .x{width:42px;height:42px;border-radius:50%;border:1px solid var(--line,#e5e7ea);background:#fff;font-size:22px;line-height:1;cursor:pointer}\
.mm-full .grid{max-width:var(--max,1240px);margin:0 auto;padding:8px 32px 60px;display:grid;grid-template-columns:repeat(4,1fr);gap:36px 28px}\
.mm-full section{padding:0!important;margin:0;background:none}.mm-full h3{font-size:17px;font-weight:700;padding-bottom:10px;margin-bottom:10px;border-bottom:2px solid var(--brand-key,#8FCFCB)}\
.mm-full h3 a{font-size:17px;font-weight:700}\
.mm-full ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}\
.mm-search{position:fixed;inset:0;z-index:210;background:rgba(27,29,31,.45);display:none;align-items:flex-start;justify-content:center;padding-top:12vh;font-family:\"Pretendard Variable\",Pretendard,-apple-system,\"Apple SD Gothic Neo\",\"Noto Sans KR\",sans-serif}\
.mm-search.on{display:flex}\
.mm-search .box{width:min(640px,92vw);background:#fff;border-radius:20px;padding:20px;box-shadow:0 20px 60px rgba(0,0,0,.2)}\
.mm-search input{width:100%;height:54px;border:1.5px solid var(--line,#e5e7ea);border-radius:14px;padding:0 18px;font:inherit;font-size:17px}\
.mm-search input:focus{outline:2px solid var(--brand-key,#8FCFCB);border-color:var(--brand,#2B7470)}\
.mm-search ul{list-style:none;margin:12px 0 0;padding:0;max-height:46vh;overflow:auto}\
.mm-search li a{display:flex;justify-content:space-between;gap:12px;padding:12px 10px;border-radius:10px;font-size:16px;font-weight:600;color:var(--ink,#1b1d1f)}\
.mm-search li a small{font-size:13px;font-weight:500;color:var(--sub,#6b7076)}\
.mm-search li a:hover,.mm-search li a:focus{background:var(--brand-soft,#EAF6F5);outline:0}\
.mm-search p{padding:14px 10px;color:var(--sub,#6b7076);font-size:15px}\
.util .fs-btn{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer}.util .fs-btn:hover{color:var(--ink,#1b1d1f)}\
@media (max-width:900px){.mm-drop{display:none!important}.mm-full .grid{grid-template-columns:1fr 1fr;gap:28px 20px;padding:4px 20px 100px}.mm-full .top{padding:18px 20px}}\
@media (max-width:560px){.mm-full .grid{grid-template-columns:1fr}}";
var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
function li(c){return '<li><a href="'+c[1]+'">'+c[0]+'</a></li>';}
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
[].slice.call(document.querySelectorAll('[aria-label="전체 메뉴"]')).forEach(function(b){if(b!==fm)b.addEventListener('click',open)});
[].slice.call(document.querySelectorAll('.tabbar a')).forEach(function(a){if(a.textContent.trim()==='메뉴')a.addEventListener('click',open)});

/* 검색 */
var sr=document.createElement('div');sr.className='mm-search';sr.setAttribute('role','dialog');sr.setAttribute('aria-modal','true');sr.setAttribute('aria-label','홈페이지 검색');
sr.innerHTML='<div class="box"><input type="search" placeholder="진료과, 의료진, 질환, 안내를 검색해 보세요" aria-label="검색어"><ul></ul></div>';
document.body.appendChild(sr);
var si=sr.querySelector('input'),sl=sr.querySelector('ul'),sLast=null;
function find(v){v=v.trim().toLowerCase();if(!v)return S.slice(0,8);return S.filter(function(x){return (x[0]+' '+x[2]).toLowerCase().indexOf(v)>-1}).slice(0,12)}
function draw(){var r=find(si.value);sl.innerHTML=r.length?r.map(function(x){return '<li><a href="'+x[1]+'">'+x[0]+'<small>'+(x[2]||'').split(' ')[0]+'</small></a></li>'}).join(''):'<p>찾는 내용이 없어요. 대표전화 1500-0000으로 문의해 주세요.</p>'}
function sOpen(e){if(e)e.preventDefault();sLast=document.activeElement;sr.classList.add('on');si.value='';draw();si.focus();}
function sClose(){sr.classList.remove('on');if(sLast&&sLast.focus)sLast.focus();}
si.addEventListener('input',draw);
si.addEventListener('keydown',function(e){if(e.key==='Enter'){var a=sl.querySelector('a');if(a)location.href=a.getAttribute('href')}});
sr.addEventListener('click',function(e){if(e.target===sr)sClose()});
[].slice.call(document.querySelectorAll('[aria-label="검색"]')).forEach(function(b){b.addEventListener('click',sOpen)});

document.addEventListener('keydown',function(e){if(e.key==='Escape'){if(fm.classList.contains('on'))close();if(sr.classList.contains('on'))sClose();var d=document.querySelector('.mm-drop');if(d)d.classList.remove('on');}});

/* 글자 크기: 보통 → 크게 → 더 크게 */
var Z=[1,1.12,1.25],zi=0;
try{zi=parseInt(localStorage.getItem('saebom-fs')||'0',10)||0}catch(e){}
function zoom(){document.body.style.zoom=Z[zi];[].slice.call(document.querySelectorAll('.fs-btn')).forEach(function(b){b.textContent=zi===2?'글자 크기 −':'글자 크기 +';b.setAttribute('aria-label',zi===2?'글자 크기 원래대로':'글자 크기 키우기')})}
[].slice.call(document.querySelectorAll('.fs-btn')).forEach(function(b){b.addEventListener('click',function(){zi=(zi+1)%3;try{localStorage.setItem('saebom-fs',zi)}catch(e){};zoom()})});
if(zi)zoom();
})();
