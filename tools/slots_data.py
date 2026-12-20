# 새봄대학교병원 사진 자리 목록. 코드 → (파일, 그 파일 안 순서) 는 SLOT_MAP 에 있어요.
# 형식: 코드, 폴더, 제목, 위치 설명, 비율, 장면, 꼭 넣을 것, 피할 것, 영문 프롬프트, 메모
R = {"16:9": "1920×1080", "4:3": "1600×1200", "3:2": "1800×1200", "3:4": "1200×1600", "1:1": "1200×1200", "5:3": "1600×960", "21:9": "2100×900", "4:5": "1200×1500", "2:1": "2400×1200"}

F_SPACE = "1_병원미리보기_공간"
F_NURSE = "2_간호부_장소"
F_PROF = "3_간호사_프로필"
F_DEPT = "4_진료과_센터_홈"
F_ABOUT = "5_소개_연구_교육"
F_GUARD = "6_보호자_10대_생활"
F_VID = "7_건강영상_썸네일"

# (코드, 파일, 순서(0부터), 폴더)
SLOT_MAP = []
for i in range(12): SLOT_MAP.append((f"T-{i+1:02d}", "tour.html", i, F_SPACE))
SLOT_MAP.append(("T-13", "tour.html", 12, F_SPACE)); SLOT_MAP.append(("TK-01", "tour.html", 13, F_SPACE))
SLOT_MAP.append(("N-00", "dept-nursing.html", 0, F_NURSE))
for i in range(8): SLOT_MAP.append((f"N-{i+1:02d}", "dept-nursing.html", i+1, F_NURSE))
for i in range(7): SLOT_MAP.append((f"H-{i+1:02d}", "index.html", i+5, F_DEPT))      # 전문센터 7
for i in range(4): SLOT_MAP.append((f"H-{i+8:02d}", "index.html", i+12, F_DEPT))    # 팀케어 4
for i in range(3): SLOT_MAP.append((f"RS-{i+1:02d}", "index.html", i+19, F_ABOUT)) # 홈 연구 3
for c, f in (("D-01", "dept-med.html"), ("D-03", "dept-surg.html"), ("D-05", "dept-ped.html"), ("D-07", "dept.html")):
    SLOT_MAP.append((c, f, 0, F_DEPT)); SLOT_MAP.append((c[:2] + f"{int(c[2:])+1:02d}", f, 1, F_DEPT))
SLOT_MAP += [("G-01", "first-visit.html", 0, F_GUARD), ("G-02", "prepare.html", 1, F_GUARD), ("G-03", "growth.html", 0, F_GUARD),
             ("G-04", "emergency.html", 0, F_GUARD), ("G-05", "directions.html", 0, F_GUARD),
             ("TN-01", "teens.html", 0, F_GUARD), ("TN-02", "teens.html", 1, F_GUARD), ("TN-03", "teens.html", 2, F_GUARD),
             ("TN-04", "teens.html", 3, F_GUARD), ("TN-05", "teens.html", 4, F_GUARD),
             ("A-01", "careers.html", 0, F_ABOUT), ("A-02", "education.html", 0, F_ABOUT), ("A-03", "greeting.html", 0, F_ABOUT),
             ("A-04", "group.html", 0, F_ABOUT), ("A-05", "group.html", 1, F_ABOUT), ("A-06", "give.html", 3, F_ABOUT),
             ("A-07", "structure.html", 0, F_ABOUT), ("A-09", "structure.html", 2, F_ABOUT),
             ("RS-04", "research.html", 0, F_ABOUT), ("RS-05", "research.html", 1, F_ABOUT), ("RS-06", "research.html", 2, F_ABOUT),
             ("RS-07", "research.html", 3, F_ABOUT), ("RS-08", "research.html", 4, F_ABOUT)]
for i in range(9): SLOT_MAP.append((f"V-{i+1:02d}", "videos.html", i, F_VID))

SLOT_MAP += [("IX-01", "index.html", 0, F_DEPT)]
for i in range(4): SLOT_MAP.append((f"AG-{i+1:02d}", "index.html", i+1, F_DEPT))
for i in range(3): SLOT_MAP.append((f"KD-{i+1:02d}", "index.html", i+16, F_DEPT))
for i in range(7): SLOT_MAP.append((f"CL-{i+1:02d}", "column.html", i, F_GUARD))
SLOT_MAP += [("DZ-01", "diseases.html", 0, F_GUARD), ("PR-01", "prepare.html", 0, F_GUARD), ("VC-01", "vaccines.html", 0, F_GUARD)]
for i in range(3): SLOT_MAP.append((f"GV-{i+1:02d}", "give.html", i, F_ABOUT))
for i in range(8): SLOT_MAP.append((f"MN-{i+1:02d}", "mind.html", i, F_GUARD))
for i in range(5): SLOT_MAP.append((f"SC-{i+1:02d}", "school.html", i, F_GUARD))

PRE_SPACE = "Photorealistic interior photograph of a bright, warm, modern children's hospital in Korea, natural window light, white walls with light wood details and soft mint-green accents (#8FCFCB), clean and calm, subtle friendly wall art, no readable text, no logos, no people faces, shot on a full-frame camera, 35mm lens, shallow depth of field, "
NEG = "harsh fluorescent light, dark corridor, blood, needles in focus, crying child, cartoon, text, watermark, logo, dirty, clutter"

# 코드: (제목, 비율, 장면, 꼭 넣을 것, 피할 것, 프롬프트, 메모)
D = {}
def add(code, title, ratio, scene, must, avoid, prompt, note=""):
    D[code] = (title, ratio, scene, must, avoid, prompt, note)

# ---- 병원 미리 보기 (이미 기획서에 있는 것은 build 때 합쳐요)
# ---- 홈: 전문센터 카드 (비율 3:2)
add("H-01", "소아응급의료센터 카드", "3:2", "밤에도 불이 켜진 응급센터 입구와 구급차 진입로. 안심되는 따뜻한 불빛.", "입구 유리문에서 새어 나오는 따뜻한 빛, 구급차 진입로의 민트색 선", "사이렌 불빛 과장, 사람 얼굴, 글자", "children's emergency center entrance at dusk, warm glowing lights from inside, ambulance bay with a mint stripe, reassuring atmosphere, deep blue sky, no people", "홈 '아이를 위한 전문센터' 슬라이드 1번 카드")
add("H-02", "신생아집중치료센터 카드", "3:2", "보육기 옆에 놓인 작은 모자와 담요. 아기는 보이지 않거나 담요에 가려져 있어요.", "보육기, 손뜨개 모자, 부드러운 푸른 조명", "아기 얼굴 정면, 의료기기 클로즈업", "NICU incubator with a tiny knitted hat and soft blanket inside, baby hidden under the blanket, soft blue and white light, monitors blurred, tender atmosphere", "")
add("H-03", "소아심장센터 카드", "3:2", "심장초음파 검사실. 작은 침대와 프로브, 벽에는 심장 모양 안내 그림.", "아이 크기 검사 침대, 초음파 장비(화면은 어둡게), 따뜻한 조명", "실제 환자, 수술 장면", "pediatric echocardiography room with a small examination bed and ultrasound machine, soft wall mural of balloons, calm warm light, no people", "")
add("H-04", "소아암·혈액센터 카드", "3:2", "청정 병동 복도 끝 창가 휴게 공간. 햇빛과 작은 식물.", "창가 의자, 식물, 부드러운 햇빛, 깨끗한 바닥", "항암제·수액 클로즈업, 환자 모습", "bright clean hospital corridor ending at a sunny window nook with a small armchair and a potted plant, mint accents, peaceful, no people", "")
add("H-05", "발달센터 카드", "3:2", "감각통합·놀이치료 방. 그네, 매트, 알록달록한 블록이 정돈돼 있어요.", "작은 그네, 부드러운 매트, 나무 블록, 낮은 선반", "과하게 화려한 원색, 사람", "child development therapy room with a small indoor swing, soft floor mats, wooden blocks on low shelves, pastel colors, natural light, no people", "")
add("H-06", "마음건강센터 카드", "3:2", "상담·놀이치료실. 낮은 소파와 모래놀이 상자, 따뜻한 조명.", "소파 두 개, 모래놀이 상자, 작은 피규어 선반, 커튼 사이 빛", "어두운 분위기, 사람", "child psychology counseling room with a low sofa, sand tray with miniature figures on a shelf, warm lamp light, sheer curtains, calm and safe feeling, no people", "")
add("H-07", "소아외과·당일수술센터 카드", "3:2", "수술 후 가족이 기다리는 밝은 대기 공간과 접수.", "수술 안내 모니터(글자 없이 흐리게), 편안한 의자, 이른 아침 빛", "수술실 내부, 사람", "bright day surgery center waiting lounge with comfortable armchairs, soft morning light, a status display blurred, mint plant, no people", "")
# ---- 홈: 한 팀이 봅니다 4칸 (3:4, 위에 글자가 올라가요: 어둡고 차분하게)
add("H-08", "TEAM CARE 다학제 협진", "3:4", "회의 테이블에 둘러앉은 의료진의 뒷모습, 태블릿과 차트, 밝고 차분한 톤이지만 글자가 얹혀도 읽히게 전체적으로 한 톤 어둡게.", "여러 명의 하얀 가운, 테이블 위 태블릿", "얼굴 정면, 지나친 대비", "multidisciplinary medical team seated around a meeting table in a hospital conference room, seen from behind and side, soft teal-toned lighting, slightly dark and calm, tablets on the table, no readable text", "홈 '한 아이를 한 팀이 봅니다' 첫 번째 칸. 사이트에서 위에 어두운 막을 한 겹 덮어요.")
add("H-09", "24/7 CARE 소아응급·소아중환자", "3:4", "밤의 병동 복도, 낮은 조명과 간호사 스테이션의 불빛.", "간호사 스테이션의 따뜻한 불빛, 어둡지만 따뜻한 복도", "공포스러운 어둠", "pediatric ward corridor at night, warm light from the nurses' station, low ambient light, a nurse silhouette far away, calm and safe, deep teal tones", "")
add("H-10", "MIND CARE 몸이 아픈 아이의 마음 돌봄", "3:4", "병실 창가에 앉은 아이의 뒷모습과 그 옆에 앉은 어른, 노을빛.", "창밖 노을, 아이와 어른의 뒷모습, 따뜻한 대화의 느낌", "울고 있는 모습, 얼굴 정면", "a child sitting by a hospital window with an adult sitting beside, seen from behind, warm sunset light, quiet conversation, soft teal and amber tones", "")
add("H-11", "SCHOOL & PLAY 병원학교·놀이", "3:4", "병원학교 교실의 낮은 책상과 책, 그림 도구.", "작은 책상과 의자, 칠판, 그림 도구, 창가 햇빛", "얼굴 정면", "hospital school classroom with small desks, a blackboard, art supplies, books on shelves, sunlight through window, slightly muted teal tones, no people", "")
# ---- 진료과 상단·찾아오는 길
for code, title, hero, route in (("D-01", "소아내과", "소아내과 외래 진료실과 접수 대기 공간", "본관 2층 소아내과 외래 입구와 안내 사인"),
                                 ("D-03", "소아외과", "소아외과 외래와 당일수술센터 전경", "본관 4층 소아외과 외래·당일수술센터 입구"),
                                 ("D-05", "소아청소년과", "소아청소년과 외래 진료실과 대기 공간", "본관 1층 소아청소년과 외래와 소아응급실 입구"),
                                 ("D-07", "소아청소년정신과", "소아청소년정신과 상담실과 대기 공간", "본관 3층 마음건강센터 입구")):
    add(code, f"{title} 소개 대표 이미지", "16:9", hero + ". 아이와 보호자가 처음 이 과에 올 때 보게 되는 분위기.", "밝은 자연광, 낮은 의자, 민트색 포인트, 정돈된 책상", "사람 얼굴, 의료기기 클로즈업, 글자", PRE_SPACE + hero.split(".")[0].replace("과 ", " department ") + " in a children's hospital, wide view", f"{title} 페이지 맨 위 큰 이미지")
    n = int(code[2:]) + 1
    add(f"D-{n:02d}", f"{title} 찾아오는 길", "16:9", route + ". 아이가 현관에서 이 과를 찾아 들어가는 장면을 상상하세요.", "눈에 잘 띄는 민트 선·사인(글자 없이), 넓은 복도, 엘리베이터 홀", "글자가 읽히는 사인, 사람 얼굴", PRE_SPACE + route + ", signage with no readable text, mint floor line guiding the way, wide corridor", f"{title} 페이지 맨 아래 위치 안내")
# ---- 보호자·생활
add("G-01", "도착부터 귀가까지", "16:9", "보호자와 아이가 병원 현관에서 접수·진료·수납·귀가까지 이어지는 하루의 흐름을 한 장에 보여 주는 로비 전경.", "넓은 로비, 접수대, 엘리베이터, 출구 쪽 햇빛", "사람 얼굴, 글자", PRE_SPACE + "grand lobby view with reception, elevator hall and the exit bathed in daylight, a parent and child seen as tiny silhouettes far away", "처음 오셨나요 페이지의 '도착부터 귀가까지' 영역")
add("G-02", "보호자도 챙겨요", "16:9", "보호자 휴게 공간. 따뜻한 차를 마시거나 쉴 수 있는 라운지.", "소파, 따뜻한 차 도구, 작은 식물, 창가 햇빛", "사람 얼굴", PRE_SPACE + "guardian rest lounge with a sofa, tea station and plants, window light, calming atmosphere, no people", "")
add("G-03", "키와 몸무게 기록 안내", "3:2", "성장 측정 코너. 벽에 붙은 키 재는 자와 체중계, 아이용 발판.", "벽 키 자(숫자 흐리게), 아이 체중계, 따뜻한 조명", "사람 얼굴", PRE_SPACE + "growth measuring corner with a wall height chart with soft numbers, a child's scale and a small step, warm light, no people", "")
add("G-04", "응급 연락 카드 예시", "3:2", "책상 위에 놓인 응급 연락 카드와 냉장고 자석, 휴대전화(화면 꺼짐).", "카드 모양 종이(글자 없이 줄 선만), 마그넷, 따뜻한 식탁 조명", "실제 전화번호, 글자", "top-down photo of a blank emergency contact card on a kitchen table with a fridge magnet and a phone with screen off, warm morning light, minimalist, no readable text", "카드 안 글자는 사이트에서 직접 올리니 빈 카드로 만들어 주세요")
add("G-05", "오시는 길 건물 전경", "16:9", "새봄대학교병원 본관 외관. 흰 벽과 곡선, 현관 앞 정원.", "넓은 현관, 곡선형 유리 벽, 봄 꽃나무, 푸른 하늘", "실제 병원 로고, 글자", "exterior of a modern pediatric university hospital building, white curved facade with large glass entrance, spring cherry trees in front, blue sky, no signage text, architectural photography", "")
add("TN-01", "10대 공간 대표 이미지", "16:9", "10대 환자가 편하게 쓰는 라운지. 소파, 책상, 조명, 책장.", "10대가 쓸 법한 차분한 톤, 헤드폰, 노트북, 창가 책상", "유치한 캐릭터", "teen lounge in a hospital with modern sofas, study desks, bookshelves and warm lamps, calm adult-friendly aesthetic with mint accents, no people", "")
add("TN-02", "10대 라운지", "3:2", "공부·휴식을 할 수 있는 라운지의 한 모퉁이.", "큰 테이블, 콘센트, 창가 소파", "사람 얼굴", "hospital teen lounge corner with a large table, laptops and notebooks, window sofa, natural light, no people", "")
add("TN-03", "공부·시험 준비", "3:2", "병원 안 스터디룸. 책, 노트, 스탠드.", "책상, 스탠드, 책 더미", "사람 얼굴", "quiet study room inside a hospital with desks, desk lamps, books and notebooks, soft lighting, no people", "")
add("TN-04", "친구 면회", "3:2", "친구와 함께 앉을 수 있는 면회 공간. 소파와 작은 테이블, 보드게임.", "두 사람이 앉기 좋은 구도, 보드게임", "사람 얼굴", "visitor lounge with two sofas facing a small table and a board game, window light, cozy, no people", "")
add("TN-05", "또래 프로그램 '봄친구'", "3:2", "여러 명이 둥글게 앉을 수 있는 모임 공간. 의자들이 원으로 놓여 있어요.", "둥글게 놓인 의자, 포스트잇 벽, 따뜻한 조명", "사람 얼굴", "peer support room with chairs arranged in a circle, a wall with colorful sticky notes, warm light, no people", "")
# ---- 소개·연구·교육
add("A-01", "채용 대표 이미지", "16:9", "병원 직원들이 함께 일하는 모습. 팀워크가 느껴지는 장면.", "밝은 복도, 서로 어깨를 맞대고 걷는 직원의 뒷모습", "얼굴 정면", "hospital staff in white coats and mint scrubs walking together down a bright corridor, seen from behind, teamwork feeling, warm light", "채용 페이지 맨 위")
add("A-02", "교육 대표 이미지", "16:9", "세미나실에서 전공의들이 교수의 설명을 듣는 장면.", "화이트보드, 모형 심장, 책상에 놓인 노트", "얼굴 정면", "medical education seminar room with residents seated and a professor at a whiteboard, seen from behind, laptops and notebooks, bright window light", "")
add("A-03", "왜 '새봄'인가요?", "3:2", "봄 햇살이 비치는 병원 정원, 새순이 돋은 나무.", "새순, 벚꽃 또는 연두색 잎, 벤치", "사람, 글자", "hospital garden in early spring with new green leaves and cherry blossoms, a bench, soft sunlight, a hint of white hospital building behind, peaceful", "")
add("A-04", "온마루 그룹 연결 이미지", "16:9", "병원 로비에 온마루 그룹의 느낌이 드러나는 세련되고 따뜻한 공간.", "나무와 흰색, 은은한 조명, 큰 창", "로고, 글자", PRE_SPACE + "lobby with warm minimalist design, long wooden reception, plants, large window", "")
add("A-05", "이안 씨 실습 장면", "3:2", "아동심리 전공 대학원생이 소아청소년정신과에서 아이와 놀이 활동을 하는 장면.", "짧은 흰 가운, 하늘색 셔츠, 바닥에서 아이와 함께 그림 그리는 모습, 가상 병원 마크", "아이 얼굴 정면, 실제 병원 마크", "a young Korean man in a short white coat over a light blue shirt sitting on the floor of a play therapy room drawing with a child, seen from the side, warm light, pastel room", "MODE 이안 정면 레퍼런스 사진을 첨부해서 생성하세요. 목에 건 이름표는 글자 없이.")
add("A-06", "후원금이 쓰인 곳", "16:9", "후원으로 마련된 놀이방과 보육기, 책 코너가 있는 병원 공간.", "새 책장, 놀이 매트, 보육기 일부", "사람 얼굴", PRE_SPACE + "newly furnished children's playroom with colorful soft mats and a bookshelf, sunlight", "")
add("A-07", "새봄대학교 이사장 프로필", "3:4", "60대 여성 이사장의 상반신. 차분하고 믿음직한 인상.", "단정한 정장, 은은한 미소, 밝은 배경", "과한 보정", "formal portrait of a Korean woman in her early sixties, graceful short silver-streaked hair, dark navy jacket, gentle confident smile, soft studio light, light warm gray background", "이름: 장은서. 병원장 이서하는 기존 사진(B-01)을 그대로 써요.")
add("A-09", "병원 조직도 배경", "16:9", "병원 전체를 한눈에 볼 수 있는 항공 시점의 본관과 정원.", "건물, 정원, 진입로", "글자", "aerial view of a modern pediatric university hospital campus with green gardens and walkways, spring season, bright daylight, no text", "")
# ---- 연구 (홈 3 + 연구 페이지 5)
add("RS-01", "홈 연구 이야기 이미지", "3:2", "유전체 검사로 답을 찾은 아이의 이야기. 검사실의 시험관과 아이의 그림.", "시험관, 현미경, 아이가 그린 그림 한 장", "사람 얼굴, 글자", "genomic research lab with test tubes and a microscope on a bench, a child's colorful drawing pinned on the wall, warm window light, hopeful atmosphere", "")
add("RS-02", "논문 이미지 1 (미숙아 장기 발달)", "3:2", "신생아집중치료실에서 자란 아이의 발달을 추적하는 외래. 발달 평가 장난감.", "발달 평가 도구(블록, 그림책), 작은 책상", "사람 얼굴", "developmental assessment room with wooden blocks and picture books on a small table, soft light, no people", "")
add("RS-03", "논문 이미지 2 (스크린타임·수면)", "3:2", "침대 옆에 놓인 태블릿과 곰 인형. 밤의 푸른 불빛.", "태블릿(화면 꺼짐), 인형, 침대 옆 스탠드", "아이 얼굴", "child's bedroom at night with a tablet on the bed and a teddy bear, warm bedside lamp, blue night light, no people", "")
add("RS-04", "연구 페이지 대표 이미지", "16:9", "임상연구 센터. 상담 공간과 연구 코디네이터 책상.", "책상, 서류, 노트북, 창가 빛", "사람 얼굴", "clinical research center office with desks and laptops, documents in neat stacks, window light, mint accents, no people", "")
add("RS-05", "연구 페이지 논문 1", "3:2", "미숙아 발달 연구와 같은 장면(RS-02와 같은 분위기).", "발달 검사 장난감", "사람 얼굴", "developmental toys on a small table in a pediatric clinic, soft light, no people", "RS-02와 같은 사진을 써도 돼요")
add("RS-06", "연구 페이지 논문 2", "3:2", "스크린타임·수면 연구(RS-03과 같은 분위기).", "침대와 태블릿", "아이 얼굴", "tablet and teddy bear on a bed at night, warm lamp, no people", "RS-03와 같은 사진을 써도 돼요")
add("RS-07", "연구 페이지 논문 3 (심장 수술 후 성장)", "3:2", "성장 곡선 그래프와 키 재는 자가 있는 외래 벽.", "성장 곡선 포스터(숫자 흐리게), 키 자", "사람 얼굴", "growth chart poster and a wall height ruler in a pediatric cardiology clinic, soft light, no people", "")
add("RS-08", "연구 페이지 논문 4 (열성경련 학령기)", "3:2", "뇌파 검사실. 작은 침대와 뇌파 전극 모자 모형.", "뇌파 장비, 아이용 모자 모형", "사람 얼굴", "pediatric EEG room with a small bed and a cap of electrodes on a stand, soft light, no people", "")
# ---- 영상 썸네일 (16:9)
vids = [("V-01", "아이 열, 집에서 지켜볼 것", "체온계와 해열제 대신 물컵·수건·체온계가 놓인 아이 침대 옆 협탁", "thermometer, a towel, a glass of water and a soft toy on a bedside table in warm light"),
        ("V-02", "경련할 때 보호자가 할 일", "바닥에 부드러운 매트, 옆에 놓인 시계와 휴대전화", "a soft mat on a living room floor with a clock and a phone beside it, calm warm tones"),
        ("V-03", "키 크는 습관", "키 재는 자 앞에 선 아이의 발과 벽에 그려진 키 눈금", "child's feet on a floor beside a wall height chart, sunny home hallway"),
        ("V-04", "말이 늦은 것 같을 때", "그림책을 함께 보는 보호자와 아이의 손", "an adult and child's hands holding a picture book, cozy reading corner"),
        ("V-05", "예방접종 전날과 당일", "접종 수첩, 아이 가방, 스티커가 놓인 현관 앞 테이블", "a vaccination record booklet, a small backpack and stickers on an entryway table, morning light"),
        ("V-06", "아이와 마음 이야기 시작하기", "소파에서 대화하는 어른과 아이의 뒷모습", "an adult and a child sitting on a sofa talking, seen from behind, warm lamp light"),
        ("V-07", "10대와 대화하는 법", "카페 테이블에서 이야기 나누는 두 사람의 손과 컵", "two people's hands with cups on a cafe table, teen and adult conversation, soft evening light"),
        ("V-08", "새봄 건강강좌 다시 보기", "강당 무대와 빈 객석, 스크린", "empty lecture hall with a stage and a large blank screen, warm light, rows of seats"),
        ("V-09", "이번 주 영상(큰 화면) 대표 이미지", "병원 진료실에서 보호자와 아이에게 설명하는 의사의 뒷모습", "a doctor seen from behind explaining to a parent and child in a bright exam room, soft light")]
for i, (code, t, sc, pr) in enumerate(vids):
    order = {"V-09": 0}
    add(code, t, "16:9", sc + ". 영상 첫 화면으로 쓰여요.", "한 가지 사물이나 장면에 초점, 따뜻한 자연광", "사람 얼굴 정면, 글자, 로고", "Photorealistic, " + pr + ", 16:9 composition, no readable text, no logos", "영상 썸네일. 가운데보다 왼쪽 아래에 재생 버튼이 얹혀도 괜찮게 여백을 두세요." if code != "V-09" else "페이지 맨 위 큰 영상 화면")

add("T-13", "360도 로비 파노라마", "2:1", "병원 로비를 360도로 둘러보는 화면의 대표 이미지. 좌우로 길게 이어지는 로비 전경.", "넓은 천장, 접수대, 대기 공간, 현관 빛이 한 화면에 보이게", "사람 얼굴, 글자", PRE_SPACE + "full 360 degree equirectangular panorama of a bright pediatric hospital lobby, reception, waiting area and entrance, 2:1 aspect ratio, no people", "가능하면 equirectangular 360 파노라마로, 어려우면 와이드 2:1 사진으로")
add("TK-01", "아이와 함께 읽기 큰 사진", "3:2", "병원에서 아이들만 오는 층의 모습. 낮은 손잡이와 그림 벽이 있는 복도.", "낮은 손잡이, 벽 그림, 아이 눈높이에서 본 복도", "사람 얼굴, 글자", PRE_SPACE + "corridor on the pediatric floor from a child's eye level, low handrails, soft wall mural of trees and animals, warm light, no people", "병원 미리 보기 '보기 전에 아이와 함께 읽기' 칸")
add("IX-01", "홈 안내 팝업 이미지", "3:2", "홈에 처음 들어오면 뜨는 안내창의 큰 이미지. 병원 현관과 봄.", "벚꽃 핀 병원 현관, 밝은 하늘", "글자, 사람 얼굴", "hospital entrance in early spring with blooming cherry trees, soft blue sky, bright and welcoming, no people", "")
for code, t_, sc, pr in (("AG-01", "0–2세 신생아·영아", "생후 3~18개월 아기가 보호자 품에 안겨 있거나 담요 위에 누워 있는 따뜻한 사진. 아기 얼굴은 옆모습이나 살짝 가려진 모습도 좋아요.", "Photorealistic portrait of a Korean baby around 8 months old lying on a soft cream blanket, bright airy room, a parent's hand gently touching the baby, warm natural window light, soft mint tones"),
                         ("AG-02", "3–5세 유아", "만 3~5세 아이가 그림책을 보거나 블록을 쌓으며 노는 사진. 눈이 맞닿는 정면보다 옆모습이나 고개 숙인 모습 위주.", "Photorealistic photo of a Korean child around 4 years old stacking wooden blocks on a play mat, seen from the side, bright cozy room, warm natural light, soft mint accents"),
                         ("AG-03", "6–12세 어린이", "초등학생 나이 아이가 책가방을 메고 걷거나 책상에서 공부하는 사진.", "Photorealistic photo of a Korean elementary school child around 9 years old at a desk with a notebook and pencils, smiling slightly, seen from three quarters, bright classroom-like room, soft natural light, mint accents"),
                         ("AG-04", "13–18세 청소년", "중·고등학생 나이 청소년이 창가에서 책이나 노트를 보는 사진. 교복 대신 편한 사복.", "Photorealistic photo of a Korean teenager around 15 years old by a window with headphones around the neck and a notebook, relaxed natural expression, seen from three quarters, calm soft light, mint accents")):
    add(code, t_ + " 카드", "4:5", sc, "이 나이대 아이의 사실적인 모습, 밝고 따뜻한 자연광, 피사체를 가운데 또는 약간 아래에", "병원 장면, 의료복, 글자, 로고, 아이를 불편하게 보이게 하는 연출", pr + ", portrait 4:5 composition, no text, no logos", "홈 '우리 아이는 몇 살인가요?' 카드. 세로로 큰 카드예요. 얼굴이 나오는 사진이니 모델 사용 동의가 있는 사진이나 AI 생성 얼굴만 쓰세요.")
for code, t_, pr in (("KD-01", "병원 미리 보기", "children's hospital corridor with soft mural, bright and inviting, no people"),
                     ("KD-02", "그림책·영상", "cozy reading corner in a children's hospital with picture books and a soft rug, window light, no people"),
                     ("KD-03", "10대 공간", "modern teen lounge in a hospital with sofas and study desks, calm light, no people")):
    add(code, "아이와 함께: " + t_, "3:2", t_ + " 안내 카드 이미지.", "밝고 따뜻한 톤", "사람 얼굴, 글자", "Photorealistic, " + pr, "홈 '아이와 함께' 카드")
cols = [("CL-01", "아이 열, 몇 도부터 걱정해야 할까요", "16:9", "침대에 누운 아이 옆 체온계와 물컵, 담요. 이달 칼럼 대표 이미지.", "thermometer, a glass of water and soft blanket on a bedside table, warm light"),
        ("CL-02", "아이 열, 몇 도부터 걱정해야 할까요 (목록 카드)", "3:2", "이달 칼럼(CL-01)과 같은 글의 목록 카드. 큰 사진과 겹치지 않게 다른 장면: 식탁 위 체온계와 해열제 대신 물병, 메모지.", "a digital thermometer, a water bottle and a small notepad on a kitchen table, soft morning light, no people"),
        ("CL-03", "입원 첫날, 보호자가 챙길 것", "3:2", "병실 침대 위에 펼쳐 놓은 파우치와 담요, 인형.", "overnight bag with blanket, toy and pouch on a hospital bed, warm light"),
        ("CL-04", "수술 전날 밤 아이에게 해 줄 말", "3:2", "침대 옆에 놓인 인형과 어른의 손.", "a parent's hand resting on a child's blanket with a plush toy, evening lamp light"),
        ("CL-05", "잠투정이 길어질 때", "3:2", "어두운 방의 수면등과 인형.", "child's bedroom with a soft night light and a plush toy on the pillow, no people"),
        ("CL-06", "아이가 \"학교 가기 싫어\"라고 할 때", "3:2", "현관에 놓인 책가방과 작은 신발.", "school backpack and small shoes at the front door in morning light, no people"),
        ("CL-07", "아픈 아이의 형제자매 마음", "3:2", "나란히 놓인 두 개의 작은 신발과 두 개의 컵.", "two pairs of small shoes and two cups on a table, window light, no people")]
for code, t_, ratio, sc, pr in cols:
    add(code, "칼럼: " + t_, ratio, sc, "한 가지 사물에 초점, 따뜻한 자연광", "사람 얼굴, 글자", "Photorealistic, " + pr + ", no text", "보호자 칼럼 카드")
add("DZ-01", "열성경련 설명 이미지", "16:9", "아이가 이해할 수 있게 열이 나서 누운 아이 곁에 담요와 따뜻한 수건이 놓인 장면.", "담요, 수건, 따뜻한 조명", "사람 얼굴, 경련 장면", "bedside with warm blanket, damp towel and thermometer, soft evening light, comforting, no people", "'몸이 갑자기 떨려도 네 잘못이 아니에요' 카드")
add("PR-01", "병원에 가는 건 벌이 아니에요", "16:9", "아이가 병원에 가기 전에 보는 장면. 진료실의 낮은 의자와 청진기.", "아이용 낮은 의자, 청진기, 인형", "사람 얼굴", PRE_SPACE + "child-height chair and stethoscope with a plush toy in a doctor's room, friendly feeling, no people", "준비하기 페이지 아이용 큰 칸")
add("VC-01", "주사는 몸이 병을 이기는 힘을 길러 줘요", "3:2", "접종실. 스티커와 반창고, 작은 의자.", "접종 후 받는 스티커, 반창고, 낮은 의자", "바늘이 보이는 장면", PRE_SPACE + "vaccination room with a sticker sheet, colorful bandages and a small chair, no needle visible, no people", "")
for code, t_, pr in (("GV-01", "치료비 지원", "hospital financial counseling corner with a quiet desk and tea, warm light, no people"),
                     ("GV-02", "병원학교·놀이", "hospital school classroom with art supplies on small desks, sunlight, no people"),
                     ("GV-03", "가족 쉼터", "family guest room near a hospital with a made bed, warm lamp and window, cozy, no people")):
    add(code, "후원 사용처: " + t_, "3:2", t_ + "를 보여 주는 공간.", "따뜻한 조명, 정돈된 공간", "사람 얼굴, 글자", "Photorealistic, " + pr, "후원 페이지 카드")
mind = [("MN-01", "대화 카드 '오늘 기분 어땠어?'", "식탁 위에 펼쳐진 질문 카드(글자 없이 카드만)와 컵.", "dinner table with a set of blank conversation cards fanned out and two cups, warm evening light"),
        ("MN-02", "안내문 '말을 줄였을 때'", "책상 위의 안내문(글자 없이 줄 선)과 안경.", "desk with a printed leaflet with blurred lines and reading glasses, warm light"),
        ("MN-03", "활동지 '내 기분 날씨'", "아이 책상 위 날씨 스티커와 크레용이 있는 활동지.", "child's desk with a worksheet of weather stickers and crayons, soft light"),
        ("MN-04", "활동지 '걱정 상자'", "작은 나무 상자와 접은 쪽지들.", "small wooden box with folded paper notes on a desk, soft light"),
        ("MN-05", "안내문 '학교 선생님께'", "교실 책상 위에 놓인 안내문과 연필.", "classroom desk with a leaflet and pencils, window light"),
        ("MN-06", "대화 카드 '교실 마음 체크인'", "교실 칠판 앞에 놓인 마음 카드 세트.", "set of blank feeling cards on a teacher's desk in front of a blackboard, warm light"),
        ("MN-07", "활동지 '잠 일기'", "침대 옆 협탁의 수면 일기장과 스탠드.", "sleep diary notebook and a lamp on a bedside table, night light"),
        ("MN-08", "안내문 '말하기 어려울 때'", "소파 위에 놓인 작은 쿠션과 안내 카드.", "sofa with a cushion and a small guide card, warm lamp, no people")]
for code, t_, sc, pr in mind:
    add(code, "마음건강 자료: " + t_, "3:2", sc, "한 가지 사물에 초점", "글자, 사람 얼굴", "Photorealistic, " + pr + ", no readable text", "마음건강 자료 카드(가로로 얇게 잘려요)")
for code, t_, ratio, sc, pr in (("SC-01", "병원학교 대표 이미지", "16:9", "병원학교 교실 전경. 작은 책상과 칠판, 창가.", "hospital school classroom wide view, small desks, blackboard, sunlight through large window, mint accents, no people"),
                                ("SC-02", "병원에도 학교가 있어요", "3:2", "교실 문 앞에서 본 모습. 아이들 이름표가 걸린 사물함.", "hospital classroom doorway view with lockers of child name tags (blank), colorful stickers, warm light"),
                                ("SC-03", "교실 수업", "3:2", "걸어서 올 수 있는 날의 병원학교 교실 수업 준비.", "classroom with a teacher's desk and small desks neatly arranged for lesson, light"),
                                ("SC-04", "병실 찾아가는 수업", "3:2", "병실 침대 위 이동 책상과 교재.", "hospital bed with an over-bed table holding books and pencils, window light, no people"),
                                ("SC-05", "원격 수업", "3:2", "태블릿으로 수업을 듣는 침대 위 풍경.", "tablet on a stand on an over-bed table with headphones and notebook, soft light, no people")):
    add(code, t_, ratio, sc, "따뜻한 자연광", "사람 얼굴, 글자", "Photorealistic, " + pr, "병원학교 페이지")

# ---- 기획서에서 가져온 항목 (병원 미리 보기·간호부·간호사)
add('T-01', '병원 입구', '4:3', '커다란 문을 지나면 병원이에요. 엄마 아빠 손을 잡고 들어가요. (입구 정면, 눈높이보다 약간 낮게. 문 안쪽에서 빛이 퍼지는 느낌)', '넓은 자동문, 밝은 현관, 낮은 손잡이, 휠체어·유모차 진입로', '사람 얼굴 정면, 글자, 주사 바늘·피', PRE_SPACE + "wide entrance of a children's hospital, glass automatic doors, bright lobby beyond, low planters with spring flowers, a parent and a small child seen from behind holding hands walking in, soft morning light", '병원 미리 보기 병원 입구 칸. 사이트 문장: 커다란 문을 지나면 병원이에요. 엄마 아빠 손을 잡고 들어가요.')
add('T-02', '접수하는 곳', '4:3', '어른들이 내 이름을 알려 줘요. 이름표를 받을 수도 있어요. (카운터 측면, 직원은 흐릿하게)', '낮은 접수 카운터(아이 높이 카운터 따로), 스티커·이름표', '사람 얼굴 정면, 글자, 주사 바늘·피', PRE_SPACE + "reception desk of a children's hospital with a lower child-height counter section, a basket of colorful name stickers, soft wood counter, staff blurred in background", '병원 미리 보기 접수하는 곳 칸. 사이트 문장: 어른들이 내 이름을 알려 줘요. 이름표를 받을 수도 있어요.')
add('T-03', '기다리는 곳', '4:3', '내 이름이 불릴 때까지 책을 보거나 놀아요. (대기 공간 전체가 보이는 넓은 샷)', '낮은 책장, 푹신한 의자, 작은 놀이 코너', '사람 얼굴 정면, 글자, 주사 바늘·피', PRE_SPACE + 'pediatric waiting area with a low bookshelf of picture books, soft rounded seating, small play corner with wooden toys, large window, calm and bright, no people', '병원 미리 보기 기다리는 곳 칸. 사이트 문장: 내 이름이 불릴 때까지 책을 보거나 놀아요.')
add('T-04', '진료실', '4:3', '선생님이 어디가 아픈지 물어보고, 청진기로 소리를 들어요. (의사 책상 맞은편 아이 자리에서 본 시점)', '낮은 진료 의자, 청진기, 눈높이 책상, 인형', '사람 얼굴 정면, 글자, 주사 바늘·피', PRE_SPACE + "pediatric doctor's consultation room, small child-height chair facing a wooden desk, stethoscope resting on the desk, a plush rabbit toy on a shelf, mint curtain, warm light", '병원 미리 보기 진료실 칸. 사이트 문장: 선생님이 어디가 아픈지 물어보고, 청진기로 소리를 들어요.')
add('T-05', '채혈실', '4:3', '팔에서 피를 조금 뽑아요. 따끔하고 금방 끝나요. (바늘·피 없이 방 전체)', '귀여운 팔 받침, 천장 스티커 또는 미러볼, 보호자 앉는 의자', '사람 얼굴 정면, 글자, 주사 바늘·피', PRE_SPACE + 'pediatric blood draw room, cozy chair with a padded arm rest, ceiling decorated with soft cloud decals, a parent seat beside it, calming mint colors, no needles visible, no people', '병원 미리 보기 채혈실 칸. 사이트 문장: 팔에서 피를 조금 뽑아요. 따끔하고 금방 끝나요.')
add('T-06', '사진 찍는 방', '4:3', '커다란 기계가 몸속 사진을 찍어요. 가만히 있으면 돼요. (기계 앞 정면, 문 쪽에서)', 'MRI/CT 기계를 동굴·우주선처럼 꾸민 벽면, 아이용 안내 그림', '사람 얼굴 정면, 글자, 주사 바늘·피', PRE_SPACE + "children's MRI room with a scanner wrapped in a soft ocean-themed mural, calming blue and mint lighting, a small step stool in front, clean and welcoming, no people", '병원 미리 보기 사진 찍는 방 칸. 사이트 문장: 커다란 기계가 몸속 사진을 찍어요. 가만히 있으면 돼요.')
add('T-07', '수술 전 기다리는 방', '4:3', '옷을 갈아입고, 좋아하는 인형과 함께 기다려요. (방 전체, 부드러운 조명)', '보호자 동반 침대·의자, 작은 사물함, 인형 놓는 선반', '사람 얼굴 정면, 글자, 주사 바늘·피', PRE_SPACE + 'pre-operative waiting room for children, small bed beside a parent armchair, shelf with plush toys, warm indirect lighting, pastel wall mural of stars, quiet atmosphere', '병원 미리 보기 수술 전 기다리는 방 칸. 사이트 문장: 옷을 갈아입고, 좋아하는 인형과 함께 기다려요.')
add('T-08', '수술실', '4:3', '자는 동안 선생님들이 아픈 곳을 고쳐 줘요. (문가에서 본 전경. 수술 도구 클로즈업 금지)', '밝은 수술실, 천장 조명, 아이용 마취 마스크 향기 키트', '사람 얼굴 정면, 글자, 주사 바늘·피', PRE_SPACE + 'modern pediatric operating room viewed from the doorway, clean bright lighting, mint-colored surgical drapes folded neatly, calm and professional, no patient, no instruments close-up', '병원 미리 보기 수술실 칸. 사이트 문장: 자는 동안 선생님들이 아픈 곳을 고쳐 줘요.')
add('T-09', '깨어나는 방', '4:3', '눈을 뜨면 간호사 선생님이 옆에 있어요. (침대 발치에서 창가 쪽으로)', '낮은 조도의 회복실, 침대 옆 간호사 의자, 따뜻한 담요', '사람 얼굴 정면, 글자, 주사 바늘·피', PRE_SPACE + "pediatric recovery room, a single small bed with a soft blanket, a nurse's chair next to it, dim warm light from a window, gentle pastel curtains, peaceful, nurse seen only as soft silhouette", '병원 미리 보기 깨어나는 방 칸. 사이트 문장: 눈을 뜨면 간호사 선생님이 옆에 있어요.')
add('T-10', '병실', '4:3', '며칠 동안 지내는 내 방이에요. 침대 옆에 보호자가 있어요. (문 쪽에서 창을 보는 전경)', '아이 침대, 보호자용 접이식 침대, 창가 책상, 개인 사물함', '사람 얼굴 정면, 글자, 주사 바늘·피', PRE_SPACE + "a child's hospital ward room with a small bed, a sofa-bed for the parent, a window desk with crayons, wall art of gentle animals, wood floor, afternoon sunlight, homey feeling", '병원 미리 보기 병실 칸. 사이트 문장: 며칠 동안 지내는 내 방이에요. 침대 옆에 보호자가 있어요.')
add('T-11', '놀이방 · 병원학교', '4:3', '놀고, 그림 그리고, 공부도 할 수 있어요. (놀이 구역과 수업 구역이 함께 보이게)', '낮은 테이블, 그림 도구, 책상과 칠판(교실 공간), 활동 중인 아이들 뒷모습', '사람 얼굴 정면, 글자, 주사 바늘·피', PRE_SPACE + 'hospital playroom and classroom combined, low tables with art supplies, a small blackboard, wooden shelves with books, children seen from behind drawing, bright and joyful, natural light', '병원 미리 보기 놀이방 · 병원학교 칸. 사이트 문장: 놀고, 그림 그리고, 공부도 할 수 있어요.')
add('T-12', '소아응급실', '4:3', '아픈 곳을 빨리 봐 주는 곳이에요. 밤에도 선생님이 있어요. (밤 시간대 외관 + 내부 불빛(안전·신뢰감))', '24시간 불 켜진 입구, 구급차 진입로, 따뜻한 조명의 접수', '사람 얼굴 정면, 글자, 주사 바늘·피', PRE_SPACE + "children's emergency room entrance at dusk, warm glowing lights from inside, ambulance bay with a mint stripe, clean and reassuring, no people, deep blue sky", '병원 미리 보기 소아응급실 칸. 사이트 문장: 아픈 곳을 빨리 봐 주는 곳이에요. 밤에도 선생님이 있어요.')
add('N-00', '간호부 대표 컷', '4:3', '간호사 2~3명이 복도에서 아이와 보호자를 안내하는 따뜻한 장면(뒷모습·옆모습)', '간호사 뒷모습·옆모습·손, 따뜻한 자연광', '얼굴 정면 클로즈업, 글자, 실제 로고', PRE_SPACE + 'two pediatric nurses in soft mint scrubs walking with a parent and child down a bright hospital hallway, seen from behind and side, warm natural light, hopeful mood', '간호부 간호부 소개 맨 위 큰 사진 (비율 4:3 → 1600×1200)')
add('N-01', '소아응급실 · 본관 1층', '5:3', '간호사가 아이 눈높이로 무릎 꿇고 손을 잡는 장면', '간호사 뒷모습·옆모습·손, 따뜻한 자연광', '얼굴 정면 클로즈업, 글자, 실제 로고', PRE_SPACE + "pediatric ER nurse kneeling to child's eye level holding the child's hand, emergency bay with warm lights, face of nurse partly turned away, calm and reassuring", '간호부 카드 01')
add('N-02', '신생아집중치료실 · 본관 5층', '5:3', '보육기 옆에서 아기 상태를 보는 간호사 손과 모니터', '간호사 뒷모습·옆모습·손, 따뜻한 자연광', '얼굴 정면 클로즈업, 글자, 실제 로고', PRE_SPACE + "NICU incubator with a tiny baby wrapped in a knit hat, a nurse's hand adjusting a blanket, soft blue and white light, monitors blurred, tender atmosphere", '간호부 카드 02')
add('N-03', '외래 · 검사실 · 본관 2층', '5:3', '간호사가 청진기 모형·인형으로 설명해 주는 장면', '간호사 뒷모습·옆모습·손, 따뜻한 자연광', '얼굴 정면 클로즈업, 글자, 실제 로고', PRE_SPACE + "outpatient nurse showing a stuffed bear with a toy stethoscope to a small child seated on a parent's lap, bright exam room, mint accents", '간호부 카드 03')
add('N-04', '당일수술센터 · 회복실 · 본관 4층', '5:3', '회복실에서 침대 옆 간호사, 부드러운 빛', '간호사 뒷모습·옆모습·손, 따뜻한 자연광', '얼굴 정면 클로즈업, 글자, 실제 로고', PRE_SPACE + 'recovery bay in a pediatric day surgery center, nurse seated beside a sleeping child under a soft blanket, gentle warm light, quiet', '간호부 카드 04')
add('N-05', '소아병동 · 본관 6층', '5:3', '병실에서 아침 체온 재는 간호사, 보호자와 대화', '간호사 뒷모습·옆모습·손, 따뜻한 자연광', '얼굴 정면 클로즈업, 글자, 실제 로고', PRE_SPACE + "pediatric ward nurse taking a child's temperature in the morning, parent sitting on the bed edge, sunlit room with window, friendly conversation", '간호부 카드 05')
add('N-06', '소아혈액종양병동 · 본관 7층', '5:3', '청정 병동 복도·병실, 마스크 쓴 남자 간호사(장도윤 간호사)가 손 씻는 장면', '간호사 뒷모습·옆모습·손, 따뜻한 자연광', '얼굴 정면 클로즈업, 글자, 실제 로고', PRE_SPACE + 'clean pediatric oncology ward corridor, a male Korean nurse in mask and mint scrubs washing hands at a sink, seen from the side, soft bright light, warm wood, calm', '간호부 카드 06')
add('N-07', '마음건강센터 · 본관 3층', '5:3', '놀이방에서 간호사와 아이가 그림 그리는 장면', '간호사 뒷모습·옆모습·손, 따뜻한 자연광', '얼굴 정면 클로즈업, 글자, 실제 로고', PRE_SPACE + 'child psychiatry play room, a nurse sitting on the floor drawing with a child, soft rug, pastel colors, warm window light, quiet and safe', '간호부 카드 07')
add('N-08', '놀이방 · 병원학교 · 본관 6층', '5:3', '수액대를 끌고 병원학교로 가는 아이와 간호사', '간호사 뒷모습·옆모습·손, 따뜻한 자연광', '얼굴 정면 클로즈업, 글자, 실제 로고', PRE_SPACE + 'a child with an IV pole walking beside a nurse toward a hospital classroom, bright corridor, rainbow wall decals, hopeful mood, seen from behind', '간호부 카드 08')
add('P-01', '강은채 간호부장', '1:1', '50대 초반, 단정한 단발, 온화하고 단단한 인상. 가슴 위 상반신, 옅은 민트 또는 흰 배경, 민트색 간호복, 가볍게 웃는 표정.', '정면에서 약간 비스듬히, 목에 이름표(글자 없음)', '과한 보정, 실존 인물 사진', 'portrait of a Korean woman in her early fifties, neat short hair, warm composed smile, white nurse coat over mint scrubs, soft studio light, pale mint background', '간호사 프로필. 실존 인물 사진은 쓰지 마세요.')
add('P-02', '서지안 수간호사 · 소아응급실', '1:1', '40대 초반, 묶은 머리, 차분하고 또렷한 눈매. 가슴 위 상반신, 옅은 민트 또는 흰 배경, 민트색 간호복, 가볍게 웃는 표정.', '정면에서 약간 비스듬히, 목에 이름표(글자 없음)', '과한 보정, 실존 인물 사진', 'portrait of a Korean woman in her early forties, hair tied back, calm confident look, mint scrubs, soft light, light background', '간호사 프로필. 실존 인물 사진은 쓰지 마세요.')
add('P-03', '백다온 책임간호사 · 신생아집중치료실', '1:1', '30대 중반, 부드러운 인상, 다정한 미소. 가슴 위 상반신, 옅은 민트 또는 흰 배경, 민트색 간호복, 가볍게 웃는 표정.', '정면에서 약간 비스듬히, 목에 이름표(글자 없음)', '과한 보정, 실존 인물 사진', 'portrait of a Korean woman in her mid thirties, gentle smile, mint scrubs, soft light, light background', '간호사 프로필. 실존 인물 사진은 쓰지 마세요.')
add('P-04', '한소율 책임간호사 · 소아병동', '1:1', '30대 후반, 밝은 표정, 반묶음 머리. 가슴 위 상반신, 옅은 민트 또는 흰 배경, 민트색 간호복, 가볍게 웃는 표정.', '정면에서 약간 비스듬히, 목에 이름표(글자 없음)', '과한 보정, 실존 인물 사진', 'portrait of a Korean woman in her late thirties, half-up hair, bright friendly smile, mint scrubs, soft light, light background', '간호사 프로필. 실존 인물 사진은 쓰지 마세요.')
add('P-05', '장도윤 간호사 · 소아혈액종양병동', '1:1', '30대 중반 남성, 단정한 짧은 머리, 믿음직한 미소. 가슴 위 상반신, 옅은 민트 또는 흰 배경, 민트색 간호복, 가볍게 웃는 표정.', '정면에서 약간 비스듬히, 목에 이름표(글자 없음)', '과한 보정, 실존 인물 사진', 'portrait of a Korean man in his mid thirties, short neat hair, reliable friendly smile, mint scrubs, soft light, light background', '간호사 프로필. 실존 인물 사진은 쓰지 마세요.')
add('P-06', '임세아 간호사 · 마음건강센터', '1:1', '30대 초반, 긴 머리, 편안하고 조용한 인상. 가슴 위 상반신, 옅은 민트 또는 흰 배경, 민트색 간호복, 가볍게 웃는 표정.', '정면에서 약간 비스듬히, 목에 이름표(글자 없음)', '과한 보정, 실존 인물 사진', 'portrait of a Korean woman in her early thirties, long hair, relaxed quiet smile, cream cardigan over mint scrubs, soft light, light background', '간호사 프로필. 실존 인물 사진은 쓰지 마세요.')

# ---- 직업 인터뷰 (interview.html · interview-lee.html · interview-jang.html) — 2026-12-20 추가
# 인물 얼굴은 레퍼런스 사진을 꼭 붙여서 만드세요: 이서하 = B-01, 장도윤 = P-05
F_IV = "8_직업인터뷰"
for c, f in (("IV-01", "interview-lee.html"), ("IV-02", "interview-lee.html"), ("IV-03", "interview-lee.html"), ("IV-04", "interview-lee.html"), ("IV-05", "interview.html"),
             ("IV-11", "interview-jang.html"), ("IV-12", "interview-jang.html"), ("IV-13", "interview-jang.html"), ("IV-14", "interview-jang.html"), ("IV-15", "interview-jang.html"), ("IV-16", "interview.html")):
    SLOT_MAP.append((c, f, -1, F_IV))
LEE_REF = "같은 얼굴 유지: 레퍼런스 B-01(이서하 병원장)을 얼굴 기준 이미지로 꼭 붙여 주세요. 50대 초반 한국 여성, 검은 머리를 뒤로 낮게 묶음, 흰 가운 왼팔에 새봄 민트 패치."
JANG_REF = "같은 얼굴 유지: 레퍼런스 P-05(장도윤 간호사)를 얼굴 기준 이미지로 꼭 붙여 주세요. 한국 남성 간호사, 짧고 단정한 검은 머리, 민트색 반팔 V넥 간호복."
IV_LEE = "Korean woman in her early fifties with black hair tied back in a low ponytail, gentle composed smile, white doctor's coat with a small round mint emblem patch on the left sleeve over a cream blouse, same face as the reference image"
IV_JANG = "Korean male nurse around thirty with short neat black hair, kind reliable smile, short-sleeve mint-green V-neck scrubs, a blank name badge, same face as the reference image"
add("IV-01", "이서하 병원장 인터뷰 대표 사진", "4:5", "마음건강센터 진료실의 낮은 탁자 옆 의자에 앉아 카메라를 보며 은은하게 웃는 이서하 병원장. 허리 위 상반신, 뒤로 크레용 통과 그림책 선반이 부드럽게 흐려져 있어요.", "B-01과 같은 얼굴, 흰 가운과 왼팔 민트 패치, 낮은 탁자 위 크레용 통, 창가 자연광", "다른 사람 얼굴, 과한 보정, 글자, 실제 병원 로고", f"Photorealistic editorial interview portrait of a {IV_LEE}, seated beside a low wooden table in a bright child psychiatry consultation room, a cup of crayons and drawing paper on the table, picture-book shelf softly blurred behind, warm natural window light, mint accents, 85mm lens, shallow depth of field, portrait 4:5", "인터뷰 맨 위 큰 사진. " + LEE_REF)
add("IV-02", "진료실에서 아이와 그림 그리기", "16:9", "진료실 낮은 탁자에서 7~8세 아이와 함께 그림을 그리는 이서하 병원장. 병원장은 옆모습, 아이는 뒷모습이라 얼굴이 보이지 않아요.", "B-01과 같은 얼굴(옆모습), 크레용과 그림 종이, 아이 키에 맞춘 낮은 의자, 따뜻한 자연광", "아이 얼굴 정면, 글자, 울고 있는 아이", f"Photorealistic wide photo of a {IV_LEE}, seen in profile, sitting at a low table drawing with crayons together with a seven-year-old child seen from behind, bright pastel consultation room, sunlight through sheer curtains, warm and calm, 16:9", "Q3 '진료실에서 가장 먼저 하는 일' 아래. " + LEE_REF)
add("IV-03", "아침 병동 복도를 걷는 병원장", "3:2", "아침 햇살이 드는 병동 복도를 민트 간호복의 간호사와 나란히 걸으며 이야기하는 이서하 병원장. 간호사는 뒷모습이나 흐리게.", "B-01과 같은 얼굴(옆모습 또는 4분의 3 측면), 아침 햇빛, 넓고 밝은 병동 복도, 낮은 손잡이", "간호사 얼굴 정면, 글자, 어두운 복도", f"Photorealistic photo of a {IV_LEE}, walking down a bright pediatric ward corridor in morning sunlight beside a nurse in mint scrubs seen from behind, talking, three-quarter side view, low handrails and soft wall art, 3:2", "Q6 '몸이 아픈 아이의 마음' 아래. " + LEE_REF)
add("IV-04", "진료실 서랍 속 아이들의 그림", "3:2", "진료실 책상 서랍을 열면 아이들이 두고 간 그림과 편지가 모여 있어요. 맨 위에는 크레용으로 그린 해 그림. 이서하 병원장의 손이 그림 한 장을 꺼내고 있어요.", "크레용 해 그림, 접힌 편지, 손만(얼굴 없음), 흰 가운 소매 끝", "읽히는 글자, 아이 이름, 얼굴", "Photorealistic close-up of an open wooden desk drawer filled with children's crayon drawings and folded letters, a bright yellow crayon sun drawing on top, a woman's hand in a white coat sleeve gently lifting one drawing, warm desk lamp light, no readable text, 3:2", "Q4 '기억에 남는 아이' 아래. 손만 나와서 얼굴 레퍼런스는 없어도 돼요.")
add("IV-05", "목록 카드: 이서하 병원장", "4:5", "직업 인터뷰 목록 카드 사진. IV-01과 같은 사진을 써도 되고, 창가에 서서 웃는 다른 상반신 컷이어도 좋아요.", "B-01과 같은 얼굴, 흰 가운, 밝은 배경", "다른 사람 얼굴, 글자", f"Photorealistic half-body portrait of a {IV_LEE}, standing by a bright window in a children's hospital, warm smile, soft mint background tones, portrait 4:5", "IV-01과 같은 사진을 써도 돼요. " + LEE_REF)
add("IV-11", "장도윤 간호사 인터뷰 대표 사진", "4:5", "본관 7층 소아혈액종양병동 간호사실 앞에서 태블릿을 들고 카메라를 보며 웃는 장도윤 간호사. 허리 위 상반신, 뒤로 청정 병동 복도가 흐려져 있어요.", "P-05와 같은 얼굴, 민트 반팔 간호복, 목에 건 청진기, 글자 없는 이름표, 밝은 병동", "다른 사람 얼굴, 과한 보정, 글자, 실제 병원 로고", f"Photorealistic editorial interview portrait of a {IV_JANG}, a stethoscope around the neck, holding a tablet in front of a pediatric oncology ward nurses' station, clean bright corridor softly blurred behind, warm natural light, mint accents, 85mm lens, portrait 4:5", "인터뷰 맨 위 큰 사진. " + JANG_REF)
add("IV-12", "병실에서 아이와 눈높이 맞추기", "16:9", "병실 침대 옆에 한쪽 무릎을 꿇고 앉아 아이와 눈높이를 맞춰 레고 블록을 함께 들고 이야기하는 장도윤 간호사. 아이(8~9세, 비니 모자, 마스크)는 뒷모습이나 옆모습.", "P-05와 같은 얼굴, 아이 침대, 창가의 레고 성, 수액 걸이(바늘 안 보이게), 따뜻한 오후 빛", "아이 얼굴 정면, 바늘, 피, 울고 있는 아이", f"Photorealistic wide photo of a {IV_JANG}, kneeling on one knee beside a child's hospital bed at eye level with an eight-year-old boy wearing a beanie and a mask seen from behind, both holding colorful toy bricks, a brick castle on the windowsill, IV pole with no needle visible, warm afternoon light, 16:9", "Q4 '남자 간호사로 일한다는 것' 아래. " + JANG_REF)
add("IV-13", "항암제 이중 확인", "3:2", "다른 간호사와 둘이서 수액 백 라벨을 한 줄씩 손가락으로 짚으며 확인하는 장면. 장도윤 간호사는 옆모습, 동료는 손과 어깨만.", "P-05와 같은 얼굴(옆모습), 빛 가림 수액 백, 손가락으로 짚는 손, 집중한 표정", "읽히는 라벨 글자, 바늘, 피", f"Photorealistic photo of a {IV_JANG}, seen in profile, and a second nurse whose hands and shoulder are visible, both pointing at the label of an IV medication bag in a light-protective cover, double-checking together, focused, clean medication room, no readable text, no needle, 3:2", "Q2 '하루는 어떻게 흘러가요?' 아래. " + JANG_REF)
add("IV-14", "퇴원하는 날의 박수", "3:2", "병동 복도에서 풍선을 든 아이와 보호자가 엘리베이터 쪽으로 걸어가고(뒷모습), 양옆에 간호사와 의료진이 박수를 쳐요. 장도윤 간호사는 앞쪽에서 웃으며 박수.", "P-05와 같은 얼굴, 풍선, 복도 양옆에 선 의료진, 기쁜 분위기, 밝은 빛", "아이 얼굴 정면, 글자, 어두운 복도", f"Photorealistic photo of a joyful hospital discharge moment in a bright pediatric ward corridor, a child holding balloons walking toward the elevator with a parent, both seen from behind, nurses and staff lining both sides applauding, a {IV_JANG} in the foreground clapping and smiling, 3:2", "Q5 '기억에 남는 아이' 아래. " + JANG_REF)
add("IV-15", "밤 근무 라운딩", "3:2", "불을 켜지 않은 밤 병실에서 작은 침대 조명 아래 잠든 아이의 수액 속도를 확인하는 장도윤 간호사. 어둡지만 따뜻하고 안전한 느낌.", "P-05와 같은 얼굴(옆모습), 작은 조명, 잠든 아이(담요에 가려 얼굴 안 보임), 따뜻한 빛", "공포스러운 어둠, 바늘, 아이 얼굴", f"Photorealistic night photo of a {IV_JANG}, seen in profile, quietly checking an IV pump beside a sleeping child covered with a blanket in a dark hospital room lit only by a small warm bedside light, calm and safe atmosphere, 3:2", "Q7 '나만의 방식' 아래. " + JANG_REF)
add("IV-16", "목록 카드: 장도윤 간호사", "4:5", "직업 인터뷰 목록 카드 사진. IV-11과 같은 사진을 써도 되고, 병동 창가에서 웃는 다른 상반신 컷이어도 좋아요.", "P-05와 같은 얼굴, 민트 간호복, 밝은 배경", "다른 사람 얼굴, 글자", f"Photorealistic half-body portrait of a {IV_JANG}, standing by a bright window in a pediatric ward, warm smile, soft mint background tones, portrait 4:5", "IV-11과 같은 사진을 써도 돼요. " + JANG_REF)
# ---- 장도윤 간호사의 하루 카드뉴스 (interview-jang.html) — 2026-12-20 추가, 비율 5:3
from interview_data import JANG as _J, LEE as _L
for _P, _f, _who, _face, _look, _ref in ((_J, "interview-jang.html", "장도윤 간호사", "P-05", "민트 반팔 V넥 간호복", JANG_REF), (_L, "interview-lee.html", "이서하 병원장", "B-01", "흰 가운과 왼팔 민트 패치", LEE_REF)):
    _desc = IV_JANG if _P is _J else IV_LEE
    for _i, _c in enumerate(_P["day_cards"]):
        SLOT_MAP.append((_c["code"], _f, -1, F_IV))
        add(_c["code"], f"{_who} 하루 카드 {_i+1:02d} · {_c['time']} {_c['title']}", "5:3", _c["scene"] + ".",
            f"{_face}와 같은 얼굴, {_look}, 밝고 따뜻한 병원 빛, 피사체는 가운데(위아래가 조금 잘려도 괜찮게)",
            "아이 얼굴 정면, 바늘, 피, 읽히는 글자, 실제 병원 로고",
            f"Photorealistic photo of a {_desc}, {_c['prompt']}, mint accents, 5:3 composition, no readable text, no logos",
            f"{_who}의 하루 카드뉴스 {_i+1}번째 카드 ({_c['time']} {_c['title']}). " + _ref)
