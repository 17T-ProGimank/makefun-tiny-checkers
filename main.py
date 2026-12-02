import json,os,urllib.request as R
V=os.environ['MAKEFUN_ENV_URL']
def Q(p,b):
 q=R.Request(V+p,json.dumps(b).encode(),{'content-type':'application/json'})
 return json.load(R.urlopen(q))
FL=[(i%4)*2+(i//4)%2 for i in range(32)]
ST=[-1]*128;JP=[-1]*128;AJ=[0]*32;DR=((2,3),(0,1),(2,3,0,1))
for s in range(32):
 for d,(x,y) in enumerate(((-1,-1),(-1,1),(1,-1),(1,1))):
  r,c=s//4+x,FL[s]+y
  if 0<=r<8 and 0<=c<8:ST[s*4+d]=r*4+c//2;AJ[s]|=1<<ST[s*4+d]
  r+=x;c+=y
  if 0<=r<8 and 0<=c<8:JP[s*4+d]=r*4+c//2
def jp(t,s,p,n,c,oc,th,out,g):
 ds=DR[t if not g else 2];f=(p&63)-1
 a=False
 for d in ds:
  l=JP[s*4+d]
  if l<0:continue
  m=ST[s*4+d]
  if (th>>m)&1 and not (oc>>l)&1:
   a=1;q=p|(l+1)<<(6*n)
   if g or l//4!=7-7*t:jp(t,l,q,n+1,c|(1<<m),oc&~(1<<m),th&~(1<<m),out,g)
   else:out.append((f|l<<5|1024,c|1<<m,q))
 if c and not a:out.append((f|s<<5,c,p))
def gen(B,W,K,t):
 O=(B,W)[t];P=(W,B)[t];c=[];o=[];u=B|W;m=O
 while m:
  b=m&-m;m^=b;s=b.bit_length()-1
  if P&AJ[s]:jp(t,s,s+1,1,0,B|W,P,c,(K>>s)&1)
  ds=DR[2 if(K>>s)&1 else t]
  for d in ds:
   l=ST[s*4+d]
   if l>=0 and not(u>>l)&1:
    cr=(l//4==7-7*t and not(K>>s)&1)*1024
    o.append((s|l<<5|cr,0,(s+1)|(l+1)<<6))
 return c or o
CN=[(7-abs(2*FL[i]-7))//2 for i in range(32)]
KG=[200+2*CN[i]for i in range(32)]
MN=[100+i//4*5+CN[i]-(4 if FL[i]%7==0 else 0)+(6 if i<4 else 0)for i in range(32)]
def do(B,W,K,t,mv,c):
 s=mv&31;e=(mv>>5)&31;g=(K>>s)&1
 if t:W^=1<<s|1<<e;B&=~c
 else:B^=1<<s|1<<e;W&=~c
 K&=~c
 if g:K=K^1<<s|1<<e
 elif e//4==7-7*t:K|=1<<e
 return B,W,K
def sc(B,W,K):
 s=0;mt=0;n=0
 for d,g in((W,-1),(B,1)):
  m=d
  while m:
   b=m&-m;m^=b;i=b.bit_length()-1;n+=1
   if(K>>i)&1:s+=g*KG[i];mt+=200*g
   else:s+=g*MN[i if g>0 else 31-i];mt+=100*g
 return s+mt*(24-n)//24
TT={};NN=0;LIM=10000;HI=[0]*2048;KI=[0]*512
class X(Exception):pass
def sea(B,W,K,t,q,d,a,b,pl):
 global NN
 NN+=1
 if NN>LIM:raise X
 if len(TT)>400000:TT.clear()
 if q>39:return 0
 k=(B,W,K,t,q);e=TT.get(k)
 if e and e[0]>=d and (e[2]==0 or (e[2]==1 and e[1]>=b) or (e[2]==2 and e[1]<=a)):return e[1]
 ms=gen(B,W,K,t)
 if ms==[]:return pl-99999
 cap=ms[0][1]>0
 if not cap and d<=0:
  v=-sc(B,W,K)if t else sc(B,W,K);TT[k]=(0,v,0,None,None);return v
 tc=e[4]if e else-1;tp=e[3]if e else-1
 def ok(m):
  mv,c,_=m
  if c==tc and mv==tp:return 1<<30
  if c:return(5+(mv>>10)+(c.bit_count()*4+(c&K).bit_count())*2)<<20
  if mv>>10:return 1<<22
  if mv|c<<11==KI[pl*2]:return(3<<20)+1
  if mv|c<<11==KI[pl*2+1]:return 3<<20
  return HI[t*1024+(mv&1023)]
 ms.sort(key=ok,reverse=1)
 bm=ms[0];bs=-10**9;ao=a
 for j,m in enumerate(ms):
  mv,c,_=m;B2,W2,K2=do(B,W,K,t,mv,c);q2=q+1 if not c else 0
  if j==0:
   v=-sea(B2,W2,K2,1-t,q2,d-1,-b,-a,pl+1)
  elif d>=3 and not c and not(mv>>10)and j>=3:
   v=-sea(B2,W2,K2,1-t,q2,d-2,-a-1,-a,pl+1)
   if a<v<b:v=-sea(B2,W2,K2,1-t,q2,d-1,-b,-a,pl+1)
  else:
   v=-sea(B2,W2,K2,1-t,q2,d-1,-a-1,-a,pl+1)
   if a<v<b:v=-sea(B2,W2,K2,1-t,q2,d-1,-b,-a,pl+1)
  if bs<v:bs=v;bm=m
  if a<v:a=v
  if b<=a:
   if not(mv>>10) and not c:
    if KI[pl*2]&2047!=mv:KI[pl*2+1]=KI[pl*2];KI[pl*2]=mv|c<<11
    HI[t*1024+(mv&1023)]+=d*d
   break
 TT[k]=(d,bs,0 if ao<bs<b else 1 if bs>=b else 2,bm[0],bm[1])
 return bs
def root(B,W,K,t,q):
 global NN,LIM
 ms=gen(B,W,K,t)
 if len(ms)<2:return ms[0]
 LIM=10000<<((B|W).bit_count()<13)
 NN=0;bm=ms[0]
 for z in range(1,40):
  try:
   cs=-10**9;cb=ms[0];a=-10**9
   for m in ms:
    mv,c,_=m;B2,W2,K2=do(B,W,K,t,mv,c)
    v=-sea(B2,W2,K2,1-t,0 if c else q+1,z-1,-10**9,-a,1)
    if cs<v:cs=v;cb=m
    if a<v:a=v
   bm=cb;ms.sort(key=lambda m:1 if m!=cb else 0)
   if 99958<cs:break
  except X:break
 return bm
def pick(g):
 p=g['position'].split();s=p[0];B=K=W=0
 for j,c in enumerate(s):
  if c in'bB':B|=1<<j
  if c in'wW':W|=1<<j
  if c in'BW':K|=1<<j
 m=root(B,W,K,p[1]!='b',int(p[2]));o='';x=m[2]
 while x:i=(x&63)-1;o+='abcdefgh'[FL[i]]+str(i//4+1);x>>=6
 return o
while 1:
 g=Q('/game',{})
 if 'done'==g['status']:break
 while 'your_move'==g['status']:
  try:m=pick(g)
  except:m=None
  if m not in(L:=g['legal_moves']):m=L[0]
  g=Q('/move',{'game':g['game'],'move':m})
