import json,os,sys,urllib.request as R
U=os.environ['MAKEFUN_ENV_URL']
def P(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 with R.urlopen(q) as r:return json.load(r)
N=[]
for i in range(32):
 r=i//4;f=i%4*2+r%2;L=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=y=-1
  if 0<=r+a<8 and 0<=f+b<8:x=(r+a)*4+(f+b)//2
  if 0<=r+2*a<8 and 0<=f+2*b<8:y=(r+2*a)*4+(f+2*b)//2
  L.append((x,y))
 N.append(L)
def nm(i):return 'abcdefgh'[i%4*2+i//4%2]+str(i//4+1)
def ni(s):return(int(s[1])-1)*4+(ord(s[0])-97)//2
def sq(t):return''.join(nm(i) for i in t)
def pa(s):return[ni(s[i:i+2])for i in range(0,len(s),2)]
def bd(z):
 m={'.':0,'b':1,'B':2,'w':-1,'W':-2};return[m[c]for c in z]
def dr(p,s):return range(4)if abs(p)==2 else(0,1)if s>0 else(2,3)
def cp(b,i,p,t,o,s):
 f=0
 for d in dr(p,s):
  a,j=N[i][d]
  if j>=0 and b[a]*s<0 and not b[j]:
   f=1;c=b[:];c[a]=0;c[i]=0;v=p
   if(s>0 and j>27)or(s<0 and j<4):v=p*2
   c[j]=v
   if v!=p:o.append(t+[j])
   else:cp(c,j,v,t+[j],o,s)
 if not f and len(t)>1:o.append(t)
def ca(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:cp(b,i,p,[i],o,s)
 return o
def ge(b,s):
 o=ca(b,s)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   for d in dr(p,s):
    a=N[i][d][0]
    if a>=0 and not b[a]:o.append([i,a])
 return o
def ap(b,t):
 c=b[:];p=c[t[0]];c[t[0]]=0
 for x,y in zip(t,t[1:]):
  if abs(y//4-x//4)==2:
   for a,j in N[x]:
    if j==y:c[a]=0
 e=t[-1]
 if p==1 and e>27:p=2
 if p==-1 and e<4:p=-2
 c[e]=p;return c
def ev(b):
 s=m=n=0
 for i,p in enumerate(b):
  if p:
   n+=1;w=100 if abs(p)==1 else 200;r=i//4;f=i%4*2+r%2;z=7-abs(2*f-7);v=w
   if abs(p)==1:v+=(r if p>0 else 7-r)*6+z
   else:v+=z+(7-abs(2*r-7))//2
   m+=w if p>0 else -w;s+=v if p>0 else -v
 if n<12:s+=m*(12-n)//12
 return s
def ok(b,t):
 p=b[t[0]];j=(len(t)-1)*100 if abs(t[1]//4-t[0]//4)==2 else 0;e=t[-1]
 return j+(20 if(p==1 and e>27)or(p==-1 and e<4)else 0)+(e//4 if p>0 else 7-e//4)*2
T={};G=[0];B=40000
class X(Exception):pass
def qs(b,s,a,be,q):
 G[0]+=1
 if G[0]>B:raise X
 v=s*ev(b)
 if v>=be:return v
 if v>a:a=v
 if q<=0:return a
 for t in ca(b,s):
  v=-qs(ap(b,t),-s,-be,-a,q-1)
  if v>=be:return v
  if v>a:a=v
 return a
def ab(b,s,d,a,be,qq):
 G[0]+=1
 if G[0]>B:raise X
 if qq>=40:return 0
 if d<=0:return qs(b,s,a,be,12)
 k=(tuple(b),s,qq if qq>30 else 0);e=T.get(k);bm=e[3]if e else None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  elif e[2]==2:be=min(be,e[1])
  if a>=be:return e[1]
 ms=ge(b,s)
 if not ms:return-100000-d
 ms.sort(key=lambda t:ok(b,t),reverse=True)
 if bm in ms:ms.remove(bm);ms.insert(0,bm)
 a0=a;bv=-10**9;mv=ms[0]
 for t in ms:
  jp=abs(t[1]//4-t[0]//4)==2
  v=-ab(ap(b,t),-s,d-1,-be,-a,0 if jp else qq+1)
  if v>bv:bv=v;mv=t
  if v>a:a=v
  if a>=be:break
 T[k]=(d,bv,0 if bv>a0 and bv<be else 1 if bv>=be else 2,mv)
 return bv
def rt(b,s,lg,qq):
 if len(lg)==1:return lg[0]
 if len(T)>200000:T.clear()
 ms=[pa(x)for x in lg]
 ms.sort(key=lambda t:ok(b,t),reverse=True)
 G[0]=0;best=sq(ms[0])
 for d in range(2,12):
  try:
   v=-10**9;bm=ms[0];a=-10**9
   for t in ms:
    jp=abs(t[1]//4-t[0]//4)==2
    w=-ab(ap(b,t),-s,d-1,-10**9,-a,0 if jp else qq+1)
    if w>v:v=w;bm=t
    if w>a:a=w
   best=sq(bm)
  except X:break
 return best
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  z=g['position'].split();b=bd(z[0]);s=1 if z[1]=='b' else-1
  m=rt(b,s,g['legal_moves'],int(z[2]))
  g=P('/move',{'game':g['game'],'move':m})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
