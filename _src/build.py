# python3 build.py -> index.html (קובץ אחד, הסרטון בפנים)
import re,base64,glob
b=lambda p,m:f"data:{m};base64,"+base64.b64encode(open(p,'rb').read()).decode()
s=open('src.html',encoding='utf-8').read()
s=s.replace('{{BG}}',f'<video class="bg" autoplay muted loop playsinline aria-hidden="true" poster="{b("poster.jpg","image/jpeg")}" src="{b("loop.mp4","video/mp4")}"></video>')
s=s.replace('{{FACE}}',b('face.jpg','image/jpeg'))
s=re.sub(r'\{\{F:([\w-]+)\}\}',lambda m:b(glob.glob(f'/home/claude/david/f/**/package/files/{m[1]}-normal.woff2',recursive=True)[0],'font/woff2'),s)
open('index.html','w',encoding='utf-8').write(s);print(len(s)//1024,'KB')
# גרסה לאוויר: הסרטון והתמונה הפותחת כקבצים נפרדים ליד הדף, כדי שייטען מהר
import os
w=s.replace(b("loop.mp4","video/mp4"),"loop.mp4").replace(b("poster.jpg","image/jpeg"),"poster.jpg")
os.makedirs('web',exist_ok=True);open('web/index.html','w',encoding='utf-8').write(w);print('web',len(w)//1024,'KB')
