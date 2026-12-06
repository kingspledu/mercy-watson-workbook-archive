"""Verify restored deliverables without modifying them. Python 3.11+."""
from pathlib import Path
import argparse,hashlib,json,sys

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('root',type=Path)
    p.add_argument('--manifest',type=Path,default=Path(__file__).with_name('manifest.json'))
    a=p.parse_args(); root=a.root.resolve(); rows=json.loads(a.manifest.read_text(encoding='utf-8'))
    failures=[]
    for row in rows:
        target=(root/row['file']).resolve()
        if not target.is_relative_to(root):
            failures.append(f"UNSAFE PATH: {row['file']}");continue
        if not target.is_file():
            failures.append(f"MISSING: {row['file']}");continue
        if target.stat().st_size!=row['bytes']:
            failures.append(f"SIZE: {row['file']}");continue
        with target.open('rb') as f: digest=hashlib.file_digest(f,'sha256').hexdigest()
        if digest!=row['sha256']:failures.append(f"HASH: {row['file']}")
    for item in failures:print(item)
    print(f'{len(rows)-len(failures)}/{len(rows)} files verified; {len(failures)} failures.')
    return 1 if failures else 0

if __name__=='__main__':sys.exit(main())
