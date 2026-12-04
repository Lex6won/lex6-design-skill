# layout-audit.html 결과(<pre id="out">)를 폭·종류별로 묶어 보여 준다. 크롬 --dump-dom 출력을 표준입력으로 받는다.
import sys,re,html,collections,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
t=sys.stdin.buffer.read().decode('utf-8','replace')
m=re.search(r'<pre id="out">(.*?)</pre>', t, re.S); r=html.unescape(m.group(1)) if m else t[:3000]
L=r.splitlines(); print('raw lines:',len(L))
u=collections.OrderedDict()
for l in L:
    mm=re.match(r'\[(\d+)px ([^\]]+)\] (.*)',l)
    if not mm: print(l); continue
    w,ctx,msg=mm.groups()
    v=ctx.split('/')[0].split(':')[0]
    if v=='dialog': v=ctx
    u.setdefault((w,re.sub(r'\d+px','N',msg)),set()).add(v)
for (w,msg),ctx in u.items(): print(w,'|',msg[:120],'|',', '.join(sorted(ctx)))
