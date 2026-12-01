import json,os,urllib.request as U
E=os.environ['MAKEFUN_ENV_URL']
def P(p,b):
 q=U.Request(E+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 with U.urlopen(q) as r:return json.load(r)
R=[i//4 for i in range(32)]
F=[(i%4)*2+R[i]%2 for i in range(32)]
N=['abcdefgh'[F[i]]+str(R[i]+1)for i in range(32)]
C=[(7-abs(2*F[i]-7))//2 for i in range(32)]
J=[];S=[];AD=[]
for s in range(32):
 j=[-1]*4;w=[-1]*4;a=0
 for d,(x,y) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r,g=R[s]+x,F[s]+y
  if 0<=r<8 and 0<=g<8:w[d]=r*4+g//2;a|=1<<w[d]
  r+=x;g+=y
  if 0<=r<8 and 0<=g<8:j[d]=r*4+g//2
 J.append(j);S.append(w);AD.append(a)
def jm(B,W,K,t,s,p,j):
 o=[];g=(K>>s)&1;v=W if t==0 else B
 if not(v&AD[s]):return o
 u=B|W
 ds=(0,1,2,3)if g else((0,1)if t==0 else(2,3))
 for d in ds:
  l=J[s][d]
  if l<0:continue
  m=S[s][d]
  if(v>>m)&1 and not(u>>l)&1:
   if t==0:B2=B^(1<<s)|(1<<l);W2=W^(1<<m)
   else:W2=W^(1<<s)|(1<<l);B2=B^(1<<m)
   K2=(K^(1<<s)|(1<<l))if g else K
   if not g and((t==0 and l>=28)or(t==1 and l<4)):o.append((p+(l,),j+(m,)))
   else:
    r=jm(B2,W2,K2,t,l,p+(l,),j+(m,))
    o+=r if r else[(p+(l,),j+(m,))]
 return o
def gn(B,W,K,t):
 O=B if t==0 else W;P=W if t==0 else B;c=[]
 m=O
 while m:
  b=m&-m;m^=b;s=b.bit_length()-1
  if P&AD[s]:c+=jm(B,W,K,t,s,(s,),())
 if c:
  o=[]
  for p,j in c:
   v=-sum(200 if(K>>x)&1 else 100 for x in j);e=p[-1]
   if not(K>>p[0])&1 and((t==0 and e>=28)or(t==1 and e<4)):v-=50
   o.append((p,j,v))
  return o
 o=[];m=O;u=B|W
 while m:
  b=m&-m;m^=b;s=b.bit_length()-1
  ds=(0,1,2,3)if(K>>s)&1 else((0,1)if t==0 else(2,3))
  for d in ds:
   l=S[s][d]
   if l>=0 and not(u>>l)&1:o.append(((s,l),(),-50 if not(K>>s)&1 and((t==0 and l>=28)or(t==1 and l<4))else 0))
 return o
VM=[100+R[i]*5+C[i]-(4 if F[i]in(0,7)else 0)+(6 if R[i]==0 else 0)for i in range(32)]
VK=[200+2*C[i]for i in range(32)]
def ap(B,W,K,t,p,j):
 s=p[0];e=p[-1];g=(K>>s)&1
 if t==0:
  B=B^(1<<s)|(1<<e)
  for x in j:W^=1<<x
 else:
  W=W^(1<<s)|(1<<e)
  for x in j:B^=1<<x
 if g:K=K^(1<<s)|(1<<e)
 elif(t==0 and e>=28)or(t==1 and e<4):K|=1<<e
 return B,W,K
def ev(B,W,K):
 s=0;mt=0;n=0
 for d,g in((B,1),(W,-1)):
  m=d
  while m:
   b=m&-m;m^=b;i=b.bit_length()-1;n+=1
   if(K>>i)&1:s+=g*VK[i];mt+=200*g
   else:s+=g*VM[i if g>0 else 31-i];mt+=100*g
 return s+mt*(24-n)//24
T={};Nn=0;L=12000
class A(Exception):pass
def sr(B,W,K,t,q,d,a,b,pl):
 global Nn
 Nn+=1
 if Nn>L:raise A
 if len(T)>400000:T.clear()
 if q>=40:return 0
 k=(B,W,K,t,q);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=gn(B,W,K,t)
 if not ms:return pl-99999
 if d<=0 and not ms[0][1]:
  v=ev(B,W,K)if t==0 else-ev(B,W,K);T[k]=(0,v,0,None);return v
 tp=e[3] if e else None
 ms.sort(key=lambda m:(m[0]!=tp,m[2]))
 bs=-10**9;bm=ms[0];ao=a
 for i,m in enumerate(ms):
  B2,W2,K2=ap(B,W,K,t,m[0],m[1]);q2=0 if m[1]else q+1
  if i:
   v=-sr(B2,W2,K2,1-t,q2,d-1,-a-1,-a,pl+1)
   if a<v<b:v=-sr(B2,W2,K2,1-t,q2,d-1,-b,-a,pl+1)
  else:v=-sr(B2,W2,K2,1-t,q2,d-1,-b,-a,pl+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=b:break
 T[k]=(d,bs,0 if ao<bs<b else 1 if bs>=b else 2,bm[0])
 return bs
def rt(B,W,K,t,q):
 global Nn,L
 ms=gn(B,W,K,t)
 if len(ms)==1:return ms[0]
 L=24000 if(B|W).bit_count()<=12 else 12000
 Nn=0;bm=ms[0]
 ms.sort(key=lambda m:m[2])
 for d in range(1,40):
  try:
   a=-10**9;cb=ms[0];cs=-10**9
   for m in ms:
    B2,W2,K2=ap(B,W,K,t,m[0],m[1])
    v=-sr(B2,W2,K2,1-t,0 if m[1]else q+1,d-1,-10**9,-a,1)
    if v>cs:cs=v;cb=m
    if v>a:a=v
   bm=cb
  except A:break
 return bm
def ch(g):
 p=g['position'].split();s=p[0];B=W=K=0
 for i,c in enumerate(s):
  if c in'bB':B|=1<<i
  if c in'wW':W|=1<<i
  if c in'BW':K|=1<<i
 return''.join(N[x]for x in rt(B,W,K,0 if p[1]=='b'else 1,int(p[2]))[0])
if __name__=='__main__':
 while True:
  g=P('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   try:m=ch(g)
   except Exception:m=None
   if m not in(g.get('legal_moves')or[]):m=g['legal_moves'][0]
   g=P('/move',{'game':g['game'],'move':m})
