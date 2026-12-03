"""把 data/villages/index.json（哪些縣市有村里資料、有哪幾場選舉）內嵌進 index.html。

各縣市的村里界線與得票在 data/villages/<縣市代碼>.json，網頁進入該縣市時才載入，不內嵌。
重新產生資料檔後執行：python3 tools/embed_villages.py
內容會寫在 index.html 的 VILLAGE-DATA:START / END 標記之間。
"""
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
idx = json.loads((root / 'data/villages/index.json').read_text(encoding='utf8'))
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
block = ('<!-- VILLAGE-DATA:START -->\n<script>window.__EV_DATA__.villIndex = ' + dump(idx) + ';</script>\n<!-- VILLAGE-DATA:END -->')
html = (root / 'index.html').read_text(encoding='utf8')
html, n = re.subn(r'<!-- VILLAGE-DATA:START -->.*?<!-- VILLAGE-DATA:END -->', lambda m: block, html, flags=re.S)
assert n == 1, 'index.html 找不到 VILLAGE-DATA 標記'
(root / 'index.html').write_text(html, encoding='utf8')
print('已內嵌', len(idx), '縣市', f'（index.html {len(html):,} 字元）')
