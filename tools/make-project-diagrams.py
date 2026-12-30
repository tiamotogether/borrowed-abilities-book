"""Build editable documentation diagrams using only project facts."""
from pathlib import Path
from html import escape
import json
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets';OUT.mkdir(exist_ok=True)
BLUE='#124BCD';ORANGE='#FF7A32';INK='#15191E';PALE='#EDF3FF'
pages=json.loads((ROOT/'downloads/layout-pages.json').read_text())['pages']
def text(x,y,s,size=26,fill=INK,weight=400):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}">{escape(s)}</text>'
def start(title,desc):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="1020" viewBox="0 0 800 1020" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc><g font-family="Noto Sans CJK SC, Microsoft YaHei, sans-serif"><rect width="800" height="1020" rx="22" fill="#FFFFFF"/>'+text(40,70,title,40,BLUE,700)+text(40,110,desc,22,'#5D687A')
def end():return '</g></svg>\n'
items=[('01','判断力的四个敌人','第1—4章','演示 · 语言 · 任务选择 · 答案验证'),('02','判断力的三个素材','第5—7章','数据 · 成本 · 哪些活必须自己干'),('03','判断力的四个战场','第8—11章','全链条 · 团队杠杆 · 系统 · 组织'),('04','判断力的一个系统','第12—15章','决策 · 场景 · 校准 · 能力自测')]
s=start('全书结构','以“借来的能力 / 自己的能力”为判断轴')
for i,(num,title,chapters,desc) in enumerate(items):
 y=150+i*200
 s+=f'<rect x="40" y="{y}" width="720" height="165" rx="12" fill="{PALE}"/>'
 s+=text(64,y+94,num,65,BLUE,700)+text(186,y+49,title,30,INK,700)+text(186,y+91,chapters,25,BLUE,600)+text(186,y+133,desc,23)
 if i<3:s+=f'<path d="M400 {y+172}v20m-6-6 6 6 6-6" stroke="{ORANGE}" stroke-width="4" fill="none"/>'
s+=text(40,986,'序言 + 15章正文 + 3项附录',25,BLUE,600)+end()
(OUT/'book-map.svg').write_text(s,encoding='utf-8')
items=[('01','想立即开始阅读','分章正文','从序言开始，按目录逐章阅读'),('02','想下载整本','PDF · '+str(pages)+'页','可点击目录，适合平板阅读或打印'),('03','想搜索全书','离线网页','下载后用浏览器打开，输入关键词'),('04','想检查自己的能力','附录B + 能力自测表','围绕一次真实任务填写和复盘')]
s=start('从哪里开始读？','先选一个问题，再打开对应内容')
for i,(num,title,way,desc) in enumerate(items):
 y=150+i*200
 s+=f'<rect x="40" y="{y}" width="720" height="165" rx="12" fill="{PALE}"/><rect x="40" y="{y}" width="7" height="165" rx="3" fill="{BLUE}"/>'
 s+=text(65,y+55,num,30,ORANGE,700)+text(134,y+49,title,30,INK,700)+text(134,y+91,way,25,BLUE,600)+text(134,y+133,desc,24)
s+=text(40,986,'阅读修订版 · 事实核查仍在进行',24,'#5D687A')+end()
(OUT/'reading-guide.svg').write_text(s,encoding='utf-8')
print('Created book-map.svg and reading-guide.svg')
