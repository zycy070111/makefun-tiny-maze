import os,sys
from glob import*
def f(s):
 a=s.split();o=[];i=1
 for _ in[0]*int(a[0]if a else 0):
  r,c=map(int,a[i:i+2]);i+=2;g=a[i:i+r];i+=r
  q=[(x,y)for x in range(r)for y in range(c)if g[x][y]=='S']
  d=dict.fromkeys(q,0);e=-1
  for x,y in q:
   if g[x][y]=='E':e=d[x,y];break
   for u,v in(x+1,y),(x-1,y),(x,y+1),(x,y-1):
    if r>u>=0<=v<c and g[u][v]!='#'and(u,v)not in d:
     d[u,v]=d[x,y]+1;q+=(u,v),
  o+=e,
 return'\n'.join(map(str,o))+'\n'*bool(o)
G=os.getenv;I=G('MAKEFUN_INPUT_DIR','/input');O=G('MAKEFUN_OUTPUT_DIR','/output');F=sorted(glob(I+'/*.in'))
if F:
 os.makedirs(O,exist_ok=1)
 for p in F:open(O+'/'+p.split('/')[-1][:-3]+'.out','w').write(f(open(p).read()))
else:sys.stdout.write(f(sys.stdin.read()))
