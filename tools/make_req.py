# 사진 요청 누적 zip 만들기. 실행: python3 tools/make_req.py   (사이트를 훑어서 아직 빈 자리만 담아요)
import re, os, sys, csv, io, zipfile, datetime, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import slots_data as s
from PIL import Image
TODAY = datetime.date.today().strftime("%Y%m%d")
ONLY = sys.argv[1] if len(sys.argv) > 1 else ""   # 예: python3 tools/make_req.py IV  → 직업 인터뷰 사진만 따로 묶어요
NAME = f"SAEBOM_사진요청_직업인터뷰_{TODAY}" if ONLY == "IV" else (f"SAEBOM_사진요청_{ONLY}_{TODAY}" if ONLY else f"SAEBOM_사진요청_누적_{TODAY}")
pat = re.compile(r'<div(?=[^>]*class="ph[ "])(?=[^>]*data-slot="([^"]+)")[^>]*></div>')
empty = {}                       # 코드 → (파일, 섹션)
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".html"): continue
    t = open(os.path.join(ROOT, f), encoding="utf-8").read()
    for m in pat.finditer(t):
        before = t[:m.start()]; k = before.rfind('<article class="cn-card">')
        in_card = k != -1 and "</article>" not in before[k:]   # 카드뉴스 안 사진은 카드 제목이 사진 뒤에 와서, 섹션 제목(h2)을 써요
        hs = re.findall(r"<h[12][^>]*>(.*?)</h[12]>" if in_card else r"<h[123][^>]*>(.*?)</h[123]>", before, re.S)
        sec = re.sub(r"<[^>]+>", "", hs[-1]).strip() if hs else ""
        empty[m.group(1)] = (f, sec)
# 간호사 프로필(P-xx)은 이니셜 원이라 별도: 사진이 아직 안 들어갔으면 요청에 포함
prof = [c for c in s.D if c.startswith("P-") and not os.path.exists(os.path.join(ROOT, "images", "nurses", c + ".webp"))]
folder_of = {c: fo for c, f, i, fo in s.SLOT_MAP}
for c in prof: folder_of[c] = s.F_PROF; empty[c] = ("dept-nursing.html", "이 병원의 간호사들")
# 사용자가 직접 제작 중이라 요청에서 뺀 코드 (사이트에는 빈 칸으로 남아 있음)
EXCLUDE = {"AG-01","AG-02","AG-03","AG-04"}
codes = [c for c in folder_of if c in empty and c not in EXCLUDE and c.startswith(ONLY)]
order = [s.F_SPACE, s.F_NURSE, s.F_PROF, s.F_DEPT, s.F_ABOUT, s.F_GUARD, s.F_VID, s.F_IV]
def key(c):
    m = re.match(r"([A-Z]+)-(\d+)", c); return (m.group(1), int(m.group(2)))
groups = collections.OrderedDict((fo, sorted([c for c in codes if folder_of[c] == fo], key=key)) for fo in order)
URL = "https://saebom-hospital.pages.dev/"

COMMON = f"""# 공통 설정 (모든 사진에 적용)

## 병원 한 줄 소개
새봄대학교병원은 세종에 있는 가상의 소아 중점 대학병원이에요. 아이가 병원에 오는 날도 무섭지 않은 하루가 되게 하는 곳이고, 브랜드 색은 **진한 민트 #2B7470 · 로빈 민트 #8FCFCB · 옅은 민트 #EAF6F5** 예요.

## 사진 톤
- 밝고 따뜻한 자연광. 병원 같은 차가운 형광등 느낌은 피해 주세요.
- 흰색 + 연한 우드 + 옅은 민트가 공간 곳곳에 자연스럽게 들어가야 해요.
- 어린이병원이지만 유치하지 않게. 캐릭터 벽화는 벽 한쪽에 은은하게만 두세요.
- 사람은 얼굴이 크게 나오지 않게 (뒷모습, 옆모습, 손, 실루엣). 아이 얼굴 정면 클로즈업은 피해 주세요.
- 사진 속 간판·표지판·화면의 글자는 읽히지 않게(또는 비워 두기). 실제 병원 로고·브랜드·인천공항 같은 실존 기관 표시는 넣지 않아요.
- 주사 바늘이 보이는 장면, 피, 울고 있는 아이, 어두운 복도는 쓰지 않아요.

## 공통 프롬프트 접두어 (공간 사진은 맨 앞에 붙이세요 — 각 항목 프롬프트에는 이미 붙어 있는 것도 있어요)
```
{s.PRE_SPACE}
```

## 공통 부정 프롬프트
```
{s.NEG}
```

## 파일 규칙
| 항목 | 기준 |
|---|---|
| 파일 이름 | **코드 그대로** (예: `T-01.png`, `N-03.jpg`). png · jpg · webp 모두 가능 |
| 크기 | 각 항목의 "권장 크기" 이상 (긴 변 1600px 이상 권장) |
| 비율 | 항목에 적힌 비율. 사이트에서 가장자리가 조금 잘려도 괜찮게 피사체는 가운데 |
| 한 사진을 두 곳에 | 같은 사진을 쓰는 자리는 "메모"에 적어 두었어요. 한 번만 만들어 두 코드 이름으로 저장하세요 |

## 보내실 때
1. 만드신 사진을 코드 이름으로 저장해 채팅에 올려 주세요. 일부만 먼저 줘도 돼요.
2. 제가 하는 일: 크기 맞추기 · WebP 변환 → 코드가 붙은 자리에 연결 → PC·모바일 화면 확인 → 올리기
3. 받은 사진은 다음 누적 zip에서 자동으로 빠져요 (사이트를 직접 훑어서 남은 자리만 다시 모아요).
"""

def csv_text(rows):
    b = io.StringIO(); w = csv.writer(b); w.writerow(["코드", "파일명", "제목", "비율", "권장 크기", "페이지", "페이지 안 위치", "메모"])
    for r in rows: w.writerow(r)
    return "\ufeff" + b.getvalue()

def item_md(c):
    title, ratio, scene, must, avoid, prompt, note = s.D[c]
    f, sec = empty[c]
    neg = s.NEG
    out = f"""### {c} · {title}

| 항목 | 내용 |
|---|---|
| 파일 이름 | `{c}.png` (또는 jpg · webp) |
| 비율 · 권장 크기 | {ratio} · {s.R.get(ratio, '')} |
| 쓰이는 곳 | {f.replace('.html', '')} 페이지 — "{sec}" ({URL}{f}) |

- **장면**: {scene}
- **꼭 넣을 것**: {must}
- **피할 것**: {avoid}
- **프롬프트(영문)**:
```
{prompt}
```
- **부정 프롬프트**: `{neg}`
"""
    if note: out += f"- **메모**: {note}\n"
    return out + "\n---\n\n"

rows_all = []
mem = {}
for fo, cs in groups.items():
    if not cs: continue
    md = f"# {fo}\n\n이 폴더 사진 {len(cs)}장. 공통 설정은 `../공통설정.md` 를 먼저 봐 주세요.\n\n"
    rows = []
    for c in cs:
        md += item_md(c)
        title, ratio, scene, must, avoid, prompt, note = s.D[c]
        f, sec = empty[c]
        rows.append([c, c + ".png", title, ratio, s.R.get(ratio, ""), f, sec, note])
    mem[f"{NAME}/{fo}/프롬프트.md"] = md
    mem[f"{NAME}/{fo}/요청목록.csv"] = csv_text(rows)
    rows_all += rows

readme = f"""# 새봄대학교병원 사진 요청 ({'직업 인터뷰 ' if ONLY == 'IV' else ('누적 ' if not ONLY else ONLY + ' ')}{TODAY})

{'직업 인터뷰 두 편(이서하 병원장 · 장도윤 간호사)에 들어갈 사진 자리만 모았어요.' if ONLY == 'IV' else '사이트에서 사진이 비어 있는 자리를 모두 모았어요.'} **총 {len(codes)}장**이에요.
이 zip 하나에 차곡차곡 모아 두었다가 한꺼번에 주셔도 돼요.

| 폴더 | 장수 | 내용 |
|---|---|---|
""" + "".join(f"| {fo} | {len(cs)} | " + {s.F_SPACE: "병원 미리 보기 12곳과 360도·아이용 큰 사진. 아이와 보호자가 읽는 실제 공간", s.F_NURSE: "간호부 대표 컷 + 장소별 카드뉴스 8곳", s.F_PROF: "간호사 6명 프로필 (지금은 이니셜 원)", s.F_DEPT: "홈 전문센터·팀케어·나이별·아이와 함께 카드, 진료과 소개와 찾아오는 길", s.F_ABOUT: "연구·교육·채용·그룹·후원·조직 소개", s.F_GUARD: "보호자 안내, 10대 공간, 칼럼·마음건강 자료·병원학교 카드", s.F_VID: "건강 영상 썸네일 9장", s.F_IV: "직업 인터뷰 2편(이서하 병원장 · 장도윤 간호사) 인물 사진. 얼굴 레퍼런스 필수"}[fo] + " |\n" for fo, cs in groups.items() if cs) + f"""
## 들어 있는 것
- `공통설정.md` — 톤, 금지 사항, 접두어·부정 프롬프트, 파일 규칙
- `요청목록_전체.csv` — 전체 목록 (엑셀로 열면 체크하며 쓰기 좋아요)
- 각 폴더의 `프롬프트.md` / `요청목록.csv` — 항목별 장면, 꼭 넣을 것, 피할 것, 영문 프롬프트
- `0_레퍼런스/` — 병원 의료진 사진 5장. 인물 컷(이사장 등)을 만들 때 조명과 톤을 맞추는 용도예요.

## 참고
- 봄이 그림(캐릭터)은 "그림책 · 영상" 페이지에만 써요. 나머지 페이지는 모두 실제 사진 톤이에요.
- `A-05`(이안 실습 장면)는 MODE의 이안 정면 레퍼런스 사진을 첨부해서 만들어야 해요.
- 병원장(이서하) 사진은 이미 있어서 요청에서 뺐어요.
- `8_직업인터뷰`는 얼굴이 나오는 인물 사진이에요. 이서하 병원장 컷은 `0_레퍼런스/B-01_이서하(병원장).png`, 장도윤 간호사 컷은 `0_레퍼런스/P-05_장도윤(간호사).png`를 얼굴 기준 이미지로 꼭 붙여 주세요. 이 폴더만 '얼굴이 크게 나오지 않게' 규칙의 예외예요.
- 직업 인터뷰 사진은 받으면 `images/photos/IV-xx.webp`로 저장하고 `python3 tools/build_interview.py`를 다시 실행하면 자리에 들어가요.
"""
mem[f"{NAME}/README.md"] = readme
mem[f"{NAME}/공통설정.md"] = COMMON
mem[f"{NAME}/요청목록_전체.csv"] = csv_text(rows_all)

zp = os.path.join("/home/claude/pack", NAME + ".zip")
os.makedirs("/home/claude/pack", exist_ok=True)
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for k, v in mem.items(): z.writestr(k, v)
    names = {"B-01": "이서하(병원장)", "B-02": "윤서준", "B-03": "오세린", "B-04": "정민혁", "B-05": "한지우"}
    for b, n in names.items():
        p = os.path.join(ROOT, "images", "photos", b + ".webp")
        if os.path.exists(p) and (ONLY != "IV" or b == "B-01"):
            im = Image.open(p).convert("RGB"); buf = io.BytesIO(); im.save(buf, "PNG")
            z.writestr(f"{NAME}/0_레퍼런스/{b}_{n}.png", buf.getvalue())
    p = os.path.join(ROOT, "images", "nurses", "P-05.webp")
    if any(c.startswith("IV-1") for c in codes) and os.path.exists(p):
        im = Image.open(p).convert("RGB"); buf = io.BytesIO(); im.save(buf, "PNG")
        z.writestr(f"{NAME}/0_레퍼런스/P-05_장도윤(간호사).png", buf.getvalue())
print(zp, len(codes))
for fo, cs in groups.items(): print(fo, len(cs))
