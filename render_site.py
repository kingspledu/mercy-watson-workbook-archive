"""Render the public catalog using only Python's standard library."""
from pathlib import Path
import json,re,html,collections
R=Path(__file__).resolve().parent
E=html.escape
BASE='https://github.com/kingspledu/mercy-watson-workbook-archive/releases/'
STYLE='''*{box-sizing:border-box}body{margin:0;background:#f4f5ef;color:#233a32;font:16px/1.65 system-ui,sans-serif}main{max-width:1150px;margin:auto;padding:32px 22px 70px}nav{display:flex;gap:20px;flex-wrap:wrap;margin-bottom:36px}a{color:#215f50}h1{font-size:clamp(2.2rem,6vw,4.4rem);line-height:1.08;max-width:850px}h2{line-height:1.25;margin-top:2em}header{padding:24px 0 38px;border-bottom:2px solid #ccd7c7}.eyebrow{letter-spacing:.14em;text-transform:uppercase;font-size:.8rem;font-weight:800}.stats,.books{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:14px;margin:24px 0}.card{background:white;padding:18px;border:1px solid #d5ddcf;border-radius:12px}.stats strong{display:block;font-size:1.9rem}.button{display:inline-block;background:#285444;color:white;padding:12px 20px;border-radius:8px;text-decoration:none;margin:6px 10px 6px 0}input{font:inherit;width:min(100%,520px);padding:12px;border:1px solid #849c8d;border-radius:7px}.table-scroll{overflow:auto;margin-top:22px}table{border-collapse:collapse;width:100%;background:white;font-size:.9rem}th,td{text-align:left;padding:14px;border-bottom:1px solid #dbe2d7}td:last-child{overflow-wrap:anywhere;min-width:240px}pre{background:#1f332c;color:#eff6ee;padding:18px;overflow:auto;border-radius:8px}code{font-size:.88em}article{max-width:850px}.notice{background:#fff5d9;padding:18px;border-left:4px solid #c39639}footer{margin-top:48px;border-top:1px solid #cad4c5;padding-top:20px;font-size:.9rem}li{margin:8px 0}a:focus-visible,input:focus-visible{outline:3px solid #cf8220;outline-offset:3px}'''
def shell(title,body):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><style>{STYLE}</style></head><body><main><nav aria-label="Main"><a href="index.html">Workbook catalog</a><a href="guide.html">Production & recovery</a><a href="manifest.json">SHA-256 manifest</a><a href="{BASE}tag/workbooks-v1">All release downloads</a></nav>{body}<footer>Independent companion resources. Original supplied books and private credentials are excluded from this public repository. Documentation audit: 7 December 2026.</footer></main></body></html>'
def inline(s):
    s=E(s)
    s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
    s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
    return s
def markdown(s):
    out=[];code=False;listing=False
    for line in s.splitlines():
        if line.startswith('```'):
            if listing:out.append('</ul>');listing=False
            out.append('</code></pre>' if code else '<pre><code>');code=not code;continue
        if code:out.append(E(line)+'\n');continue
        islist=line.startswith('- ') or bool(re.match(r'\d+\. ',line))
        if listing and not islist:out.append('</ul>');listing=False
        if islist:
            if not listing:out.append('<ul>');listing=True
            out.append('<li>'+inline(re.sub(r'^(?:- |\d+\. )','',line))+'</li>')
        elif line.startswith('#'):
            n=len(line)-len(line.lstrip('#'));out.append(f'<h{n}>'+inline(line[n:].strip())+f'</h{n}>')
        elif line:out.append('<p>'+inline(line)+'</p>')
    if listing:out.append('</ul>')
    return ''.join(out)
def main():
    m=json.loads((R/'manifest.json').read_text(encoding='utf-8'));counts=collections.Counter();rows=[]
    for x in m:
        b,c,edition=re.search(r'mercy-b(\d+)-ch(\d+)-(color|bw)',x['file']).groups();counts[int(b)]+=1
        rows.append(f'<tr><td>Book {int(b)} · Chapter {int(c)}</td><td>{"Color" if edition=="color" else "Black-and-white"}</td><td>{E(x["file"].split("/")[0])}</td><td><a href="{BASE}download/workbooks-v1/{E(x["archive"])}">{E(Path(x["file"]).name)}</a></td></tr>')
    books=''.join(f'<div class="card"><strong>Book {b}</strong><br>{n//10} chapters · {n} files</div>' for b,n in sorted(counts.items()))
    body=f'''<header><p class="eyebrow">Mercy Watson · Books 1–6</p><h1>Read. Practice.<br>Make it reproducible.</h1><p>Final workbook downloads, editable exports, and the documented production and recovery workflow in one archive.</p><a class="button" href="guide.html">Read the production guide</a><a class="button" href="{BASE}tag/workbooks-v1">Download final workbooks</a></header><div class="stats"><div class="card"><strong>6</strong>books</div><div class="card"><strong>86</strong>chapters</div><div class="card"><strong>2</strong>editions per chapter</div><div class="card"><strong>860</strong>final files</div></div><div class="books">{books}</div><h2>Five formats, one chapter collection</h2><p>Publishing PDF · Flattened A4 PDF · Canva PPTX · Canva page PNG ZIP · InDesign editable ZIP</p><p class="notice">Each file link downloads the archive containing that file. Extract all independent ZIP parts and both supplements into one folder, then verify the restored files with the SHA-256 manifest. Original production inputs require separate authorized access. <a href="guide.html">Read the recovery steps and verification limits.</a></p><h2>Find a workbook</h2><label for="q">Search by book, chapter, edition or format</label><br><input id="q" type="search" placeholder="Example: Book 3 · Chapter 12"><p id="count" aria-live="polite">860 files</p><div class="table-scroll"><table><thead><tr><th scope="col">Book / chapter</th><th scope="col">Edition</th><th scope="col">Format</th><th scope="col">File inside download ZIP</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div><script>const q=document.querySelector('#q'),rows=[...document.querySelectorAll('tbody tr')];q.addEventListener('input',()=>{{const terms=q.value.toLowerCase().trim().split(/\\s+/);let count=0;for(const row of rows){{row.hidden=!terms.every(t=>row.textContent.toLowerCase().includes(t));if(!row.hidden)count++}}document.querySelector('#count').textContent=count+' files'}});</script>'''
    (R/'index.html').write_text(shell('Mercy Watson workbook archive',body),encoding='utf-8')
    (R/'guide.html').write_text(shell('Production and recovery | Mercy Watson','<article>'+markdown((R/'REPRODUCE.md').read_text(encoding='utf-8'))+'</article>'),encoding='utf-8')
    print(f'Rendered catalog ({len(m)} files) and guide.')
if __name__=='__main__':main()
