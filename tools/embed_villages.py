"""把 data/villages_mayor_2026.json 與 data/villages_ntp_topo.json 內嵌進 index.html。

更新村里資料（例如新增其他縣市）後執行：python3 tools/embed_villages.py
內容會寫在 index.html 的 VILLAGE-DATA:START / END 標記之間。
"""
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
vill = json.loads((root / 'data/villages_mayor_2026.json').read_text(encoding='utf8'))
geo = json.loads((root / 'data/villages_ntp_topo.json').read_text(encoding='utf8'))
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
block = ('<!-- VILLAGE-DATA:START -->\n<script>window.__EV_DATA__.vill = ' + dump(vill) + ';\n'
         'window.__EV_DATA__.villGeo = ' + dump(geo) + ';</script>\n<!-- VILLAGE-DATA:END -->')
html = (root / 'index.html').read_text(encoding='utf8')
html, n = re.subn(r'<!-- VILLAGE-DATA:START -->.*?<!-- VILLAGE-DATA:END -->', lambda m: block, html, flags=re.S)
assert n == 1, 'index.html 找不到 VILLAGE-DATA 標記'
(root / 'index.html').write_text(html, encoding='utf8')
print('已內嵌：', ', '.join(vill), f'（{len(html):,} 字元）')
