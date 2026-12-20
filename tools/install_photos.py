#!/usr/bin/env python3
"""사진을 사이트에 넣는 도구.
사용: python3 tools/install_photos.py  (MAP 에 적은 '슬롯코드: 원본파일' 을 반영)
- 원본을 WebP로 줄여 images/photos/<슬롯코드>.webp 에 저장
- 해당 data-slot 의 빈 칸(<div class="ph"></div>)을 사진이 든 칸으로 바꿈
- 이미 들어간 칸은 건드리지 않음(다시 실행해도 안전)
"""
import os, re, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import slots_data as s
SRC = "/tmp/hp/saebom_home"
MAP = {  # 슬롯코드: (원본 상대경로, 자른 방식 center|top)
 "H-01": "C_공간/C-01.jpg", "H-02": "C_공간/C-02.jpg", "H-03": "C_공간/C-03.jpg",
 "H-04": "C_공간/C-04.jpg", "H-05": "C_공간/C-05.jpg", "H-06": "C_공간/C-06.jpg",
 "H-07": "C_공간/C-07.jpg", "IX-01": "C_공간/C-08.jpg",
 "H-08": "D_사람장면/D-01.jpg", "H-09": "D_사람장면/D-02.jpg",
 "H-10": "D_사람장면/D-12.jpg", "H-11": "D_사람장면/D-04.jpg",
 "KD-01": "D_사람장면/D-05.jpg", "KD-02": "D_사람장면/D-03.jpg",
 "RS-02": "F_나이별·논문/F-10.jpg", "RS-03": "F_나이별·논문/F-11.jpg",
 "AG-01": "F_나이별·논문/F-14.jpg", "AG-02": "F_나이별·논문/F-15.jpg",
 "AG-03": "F_나이별·논문/F-16.jpg", "AG-04": "F_나이별·논문/F-17.jpg",
}
PAGE = "index.html"
out = os.path.join(ROOT, "images", "photos"); os.makedirs(out, exist_ok=True)
html = open(os.path.join(ROOT, PAGE), encoding="utf-8").read()
done = []
for code, rel in MAP.items():
    im = Image.open(os.path.join(SRC, rel)).convert("RGB")
    if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.save(os.path.join(out, code + ".webp"), "WEBP", quality=82, method=6)
    alt = s.D[code][0] if code in s.D else code
    pat = re.compile(r'<div data-slot="%s" class="ph"></div>' % re.escape(code))
    new = '<div data-slot="%s" class="ph ill"><img src="images/photos/%s.webp" alt="%s" loading="lazy"></div>' % (code, code, alt)
    html, n = pat.subn(new, html)
    done.append((code, n))
open(os.path.join(ROOT, PAGE), "w", encoding="utf-8").write(html)
print(done)
