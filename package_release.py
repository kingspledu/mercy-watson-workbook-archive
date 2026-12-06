from pathlib import Path
from zipfile import ZipFile,ZIP_STORED
from collections import defaultdict
import json,html,hashlib,re
site=Path('workbook-pages')
root=Path('output/Mercy-Watson-Workbooks-Books-01-06')
archive=Path('tmp/workbook-release')
archive.mkdir(parents=True,exist_ok=True)
entries=json.loads((site/'manifest.json').read_text())
groups=defaultdict(list)
for e in entries:
 b=int(re.search(r'mercy-b(\d+)',e['file']).group(1));groups[b].append(e)
for b,items in sorted(groups.items()):
 parts=[[]]; size=0
 for e in items:
  if size+e['bytes']>1_800_000_000: parts.append([]);size=0
  parts[-1].append(e);size+=e['bytes']
 for i,part in enumerate(parts,1):
  name=f'mercy-workbooks-book-{b:02}-part-{i:02}.zip'
  with ZipFile(archive/name,'w',compression=ZIP_STORED) as z:
   for e in part:
    z.write(root/e['file'],e['file'])
    e['archive']=name
  print(name,flush=True)
(site/'manifest.json').write_text(json.dumps(entries,indent=2),encoding='utf-8')
