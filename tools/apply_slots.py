# 사진 자리(빈 .ph 박스)에 코드(data-slot)를 붙여요. build_more.py 뒤에 자동으로 실행돼요.
import re, sys, os, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import slots_data as s
pat = re.compile(r'<div(?: data-slot="[^"]*")? class="ph(?: [^"]*)?"[^>]*></div>')
by = collections.defaultdict(dict)
for code, f, i, _ in s.SLOT_MAP: by[f][i] = code
for f, m in by.items():
    p = os.path.join(ROOT, f); t = open(p, encoding="utf-8").read()
    out = []; last = 0
    for i, b in enumerate(pat.finditer(t)):
        out.append(t[last:b.start()]); txt = b.group(0)
        if i in m and 'data-slot' not in txt: txt = txt.replace('<div class="ph', '<div data-slot="%s" class="ph' % m[i], 1)
        out.append(txt); last = b.end()
    out.append(t[last:]); open(p, "w", encoding="utf-8").write("".join(out))
print("data-slot 적용")
