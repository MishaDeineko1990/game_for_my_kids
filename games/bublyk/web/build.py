"""Inline fonts and hero sprites into the single offline page. Usage: build.py OUT"""
import base64,glob,json,os,re,sys
here=os.path.dirname(os.path.abspath(__file__)); b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F=here+'/fonts/balsamiq-sans-%s-700-normal.woff2'
H={}
for p in sorted(glob.glob(here+'/sprites/*.webp')):
    h,pose=os.path.basename(p)[:-5].split('_'); H.setdefault(h,{})[pose]='data:image/webp;base64,'+b(p)
s=open(here+'/game.src.html',encoding='utf8').read()
s=s.replace('__FONT_CYR__',b(F%'cyrillic')).replace('__FONT_LAT__',b(F%'latin')).replace('__HEROES__',json.dumps(H))
open(sys.argv[1],'w',encoding='utf8').write(s); print(len(s)//1024,'KB')
