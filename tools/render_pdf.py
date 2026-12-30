"""Two-pass B5 layout with page-numbered TOC and OPC-style running furniture."""
from pathlib import Path
import asyncio,shutil,json,re
import fitz
from playwright.async_api import async_playwright
ROOT=Path(__file__).resolve().parents[1]
FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
PT=72/25.4
BLUE=(18/255,75/255,205/255);GREY=(93/255,104/255,122/255)
clean=lambda s:re.sub(r'\s+','',s)
async def main():
 meta=json.loads((ROOT/'book.json').read_text());version=meta['version']
 async with async_playwright() as p:
  browser=await p.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox'])
  page=await browser.new_page()
  await page.goto((ROOT/'docs/index.html').as_uri(),wait_until='networkidle');await page.evaluate('document.fonts.ready')
  raw=await page.pdf(print_background=True,prefer_css_page_size=True,display_header_footer=False)
  draft=fitz.open(stream=raw,filetype='pdf');mapping={}
  for item in meta['chapters']:
   needle=clean(item['title'])
   for i,pg in enumerate(draft):
    big=''.join(s['text'] for b in pg.get_text('dict')['blocks'] for line in b.get('lines',[]) for s in line.get('spans',[]) if 22<=s['size']<=25)
    if needle in clean(big):mapping[item['id']]=i;break
   assert item['id'] in mapping,item['title']
  await page.evaluate('''m=>document.querySelectorAll('.toc-page').forEach(x=>x.textContent=String(m[x.dataset.for]).padStart(3,'0'))''',mapping)
  html=await page.content();(ROOT/'docs/index.html').write_text('<!doctype html>\n'+html,encoding='utf-8')
  raw=await page.pdf(print_background=True,prefer_css_page_size=True,display_header_footer=False)
  await browser.close()
 doc=fitz.open(stream=raw,filetype='pdf')
 furniture=fitz.Font('china-s')
 for i,pg in enumerate(doc):
  assert abs(pg.rect.width-176*PT)<1 and abs(pg.rect.height-250*PT)<1
  if i==0:continue
  pg.insert_font(fontname='china-s')
  left=20*PT;right=pg.rect.width-20*PT
  pg.insert_text((left,14.2*PT),'你借来的能力｜AI时代，怎么判断哪些本事真是你的',fontname='china-s',fontsize=6.6,color=GREY)
  label='阅读修订版';pg.insert_text((right-furniture.text_length(label,fontsize=7),14.2*PT),label,fontname='china-s',fontsize=7,color=GREY)
  pg.draw_line((left,19*PT),(right,19*PT),color=(.83,.88,.98),width=.5)
  active='目录'
  for c in meta['chapters']:
   if mapping[c['id']]<=i:active=c['title']
  # Part dividers keep a short section label in the footer.
  if len(active)>32:active=active[:31]+'…'
  pg.insert_text((left,238.2*PT),active,fontname='china-s',fontsize=6.4,color=GREY)
  num=str(i).zfill(3);pg.insert_text((right-fitz.get_text_length(num,fontname='hebo',fontsize=10),238.2*PT),num,fontname='hebo',fontsize=10,color=BLUE)
 doc.set_metadata({'title':meta['title'],'subject':'B5阅读修订版；版式参考OPC大赛新星整书阅读版；事实核查未完成','author':'','keywords':'你借来的能力,B5,修订稿','creator':'Book layout renderer'})
 doc.set_toc([[1,c['title'],mapping[c['id']]+1] for c in meta['chapters']])
 dest=ROOT/meta['downloads']['pdf'];doc.save(dest,garbage=4,deflate=True)
 print(json.dumps({'pages':len(doc),'dimensions_mm':[176,250],'toc':mapping,'pdf_bytes':dest.stat().st_size},ensure_ascii=False))
 (ROOT/'downloads/layout-pages.json').write_text(json.dumps({'version':version,'pages':len(doc),'paper_mm':[176,250],'chapter_page_numbers':mapping},ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':asyncio.run(main())
