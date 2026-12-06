from pathlib import Path
import hashlib,html,json,re
site=Path(__file__).resolve().parent
root=site.parent/'output/Mercy-Watson-Workbooks-Books-01-06'
kinds={'Publishing-PDF':'출판 PDF','A4-Print-PDF':'A4 인쇄 PDF','Canva-PPTX':'Canva PPTX','Canva-PNG-ZIP':'Canva PNG ZIP','InDesign-Editable-ZIP':'InDesign ZIP'}
rows=[]; manifest=[]
for folder,label in kinds.items():
 for p in sorted((root/folder).iterdir()):
  if not p.is_file(): continue
  b,c,e=re.match(r'mercy-b(\d+)-ch(\d+)-(bw|color)-',p.name).groups()
  with p.open('rb') as f: sha=hashlib.file_digest(f,'sha256').hexdigest()
  manifest.append(dict(file=p.relative_to(root).as_posix(),bytes=p.stat().st_size,sha256=sha))
  rows.append(f'<tr><td>{int(b)}권 {int(c)}장</td><td>{"흑백" if e=="bw" else "컬러"}</td><td>{label}</td><td><a href="../output/{root.name}/{folder}/{html.escape(p.name)}">{html.escape(p.name)}</a></td></tr>')
(site/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
(site/'index.html').write_text('''<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Mercy Watson 워크북 아카이브</title>
<style>body{font:16px system-ui;color:#18283b;background:#f5f7fa;margin:0}main{max-width:1120px;margin:auto;padding:clamp(16px,5vw,64px)}h1{font-size:clamp(2rem,5vw,3.5rem)}input{font:inherit;padding:.7em;width:min(100%,28em);box-sizing:border-box}section{overflow:auto;margin-top:1rem}table{width:100%;border-collapse:collapse;background:white}th,td{text-align:left;padding:.75em;border-bottom:1px solid #dce3eb}a{color:#22589b}</style>
<main><h1>Mercy Watson 워크북 아카이브</h1><p>1~6권 · 컬러 86장 · 흑백 83장 · 파일 '''+str(len(rows))+'''개</p><p><a href="REPRODUCE.md">재현 안내</a> · <a href="manifest.json">파일 목록 및 SHA-256</a></p><label>워크북 검색 <input id="q" placeholder="예: 3권 12장, 흑백, Canva"></label><section><table><thead><tr><th>권·장</th><th>판본</th><th>형식</th><th>파일</th></tr></thead><tbody>'''+''.join(rows)+'''</tbody></table></section></main>
<script>const q=document.querySelector('#q'), rows=document.querySelectorAll('tbody tr');q.addEventListener('input',()=>{const term=q.value.trim().toLowerCase();for(const row of rows)row.hidden=!row.textContent.toLowerCase().includes(term)})</script></html>''',encoding='utf-8')
