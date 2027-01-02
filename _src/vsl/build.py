# python3 build.py -> out/vsl (הכול במסך אחד) ו-out/vsl-2 (סרטון גדול)
import re,base64,glob,os,shutil
b=lambda p,m:f"data:{m};base64,"+base64.b64encode(open(p,'rb').read()).decode()
S=open('src.html',encoding='utf-8').read()
wa=re.search(r'class="btn" href="([^"]+)"',open('../open3/src.html').read())[1]
S=S.replace('{{FACE}}',b('face.jpg','image/jpeg')).replace('{{WA}}',wa)
S=re.sub(r'\{\{F:([\w-]+)\}\}',lambda m:b(glob.glob(f'/home/claude/david/f/**/package/files/{m[1]}-normal.woff2',recursive=True)[0],'font/woff2'),S)
for v,d in(('1','vsl'),('2','vsl-2')):
    os.makedirs('out/'+d,exist_ok=True);open(f'out/{d}/index.html','w',encoding='utf-8').write(S.replace('{{V}}',v).replace('{{DIR}}',d))
for x in('vsl.mp4','poster.jpg'):shutil.copy(x,'out/vsl/'+x)
# קבצים לצפייה, הכול בפנים (עד שהדף עולה לאוויר)
for d,n in(('vsl','דוד-VSL-1-מסך-אחד'),('vsl-2','דוד-VSL-2-סרטון-גדול')):
    h=open(f'out/{d}/index.html',encoding='utf-8').read().replace('../vsl/poster.jpg',b('poster.jpg','image/jpeg')).replace('../vsl/vsl.mp4',b('prev.mp4','video/mp4'))
    open(f'{n}.html','w',encoding='utf-8').write(h)
# הגרסה שנבחרה (2.1.2027): גרסה 1 בטלפון, גרסה 2 במחשב. התיקייה final/vsl מוכנה להעלאה
os.makedirs('final/vsl',exist_ok=True)
h=S.replace('{{V}}','3').replace('{{DIR}}','vsl')
open('final/vsl/index.html','w',encoding='utf-8').write(h.replace('../vsl/',''))
for x in('vsl.mp4','poster.jpg'):shutil.copy(x,'final/vsl/'+x)
open('דוד-VSL-סופי.html','w',encoding='utf-8').write(h.replace('../vsl/poster.jpg',b('poster.jpg','image/jpeg')).replace('../vsl/vsl.mp4',b('prev.mp4','video/mp4')))
