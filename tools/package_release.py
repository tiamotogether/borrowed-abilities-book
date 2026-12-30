"""Package already-rendered files and refresh their public checksums."""
from pathlib import Path
import json,hashlib,zipfile
ROOT=Path(__file__).resolve().parents[1]
meta=json.loads((ROOT/'book.json').read_text())
base='borrowed-abilities-v'+meta['version']
downloads=ROOT/'downloads'
with zipfile.ZipFile(downloads/(base+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
    z.write(ROOT/'docs/index.html','阅读.html')
    z.write(downloads/(base+'.pdf'),'整本修订稿.pdf')
    z.write(downloads/(base+'.md'),'全书原稿.md')
    z.write(ROOT/'book.json','book.json')
paths=['downloads/'+base+ext for ext in ['.pdf','.md','.zip']]+['docs/index.html']
records=[{'path':s,'bytes':(ROOT/s).stat().st_size,'sha256':hashlib.sha256((ROOT/s).read_bytes()).hexdigest()} for s in paths]
manifest={'version':meta['version'],'date':meta['date'],'status':'draft','source_sha256':meta['sha256'],'files':records}
(downloads/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(downloads/'SHA256SUMS').write_text(''.join(f"{x['sha256']}  {x['path']}\n" for x in records))
print('Packaged',meta['version'],'and checked ZIP structure.')
with zipfile.ZipFile(downloads/(base+'.zip')) as z:assert z.testzip() is None
