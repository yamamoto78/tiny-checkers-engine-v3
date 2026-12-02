# tiny-checkers rev3: alpha-beta+TT+killer, no PVS.
import json,os,sys,urllib.request as R
E=os.getenv("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL unset")
F="abcdefgh"
S=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+1-2*(d>1);b=f+2*(d&1)-1
  S+=[a*4+b//2 if 0<=a<8 and 0<=b<8 else -1]
CR=(4026531840,15)
VM=[ord(c)+32 for c in "CLHLDDDCEIIFHKKGJNNKORRNSTTTDDDC"]
VK=[ord(c)+54 for c in "<BE?BHE?BHKEHNKEEKNHEKHB?EHB?EB<"]
NM=[F[(q&3)*2+(q>>2&1)]+str(q//4+1) for q in range(32)]
MA=100000
T={};H=[0]*2048;KL=[0]*128
N=0
class A(Exception):pass
def G(B,W,K,s):
 u=B if s==0 else W;t=W if s==0 else B;o=B|W;m=[];n=[]
 p=u
 while p:
  q=(p&-p).bit_length()-1;p&=p-1
  j(q,q,K>>q&1,o&~(1<<q),t,0,s,m)
  if not m:
   k=K>>q&1
   for d in range(4) if k else range(2*s,2*s+2):
    x=S[q*4+d]
    if x>=0 and not o>>x&1:n.append(q|x<<5)
 return m or n
def j(a,q,k,o,t,c,sd,m):
 n=0
 for d in range(4) if k else range(2*sd,2*sd+2):
  x=S[q*4+d]
  if x<0 or not t>>x&1:continue
  l=S[x*4+d]
  if l<0 or o>>l&1:continue
  n=1;e=c|1<<x
  if not k and CR[sd]>>l&1:m.append(a|l<<5|e<<10)
  else:j(a,l,k,o&~(1<<x),t&~(1<<x),e,sd,m)
 if not n and c:m.append(a|q<<5|c<<10)
def M(B,W,K,s,m):
 f=m&31;t=m>>5&31;c=m>>10;w=K>>f&1
 if s==0:B2=(B&~(1<<f))|1<<t;W2=W&~c
 else:W2=(W&~(1<<f))|1<<t;B2=B&~c
 K2=(K&~c&~(1<<f))|(1<<t if w or CR[s]>>t&1 else 0)
 return B2,W2,K2
def V(B,W,K):
 s=ma=0
 for X,P,v in ((B&~K,VM,100),(B&K,VK,120),(W&~K,VM,-100),(W&K,VK,-120)):
  ma+=v*X.bit_count()
  while X:
   q=X.bit_length()-1;X^=1<<q
   s+=P[q] if v>0 else -P[31-q]
 return s+ma*(24-(B|W).bit_count())//96
def n(B,W,K,s,q,d,a,b,p):
 global N
 N+=1
 if N>NL:raise A
 if q>=40:return 0
 m=G(B,W,K,s)
 if not m:return -MA+p
 if d<=0 and m[0]>>10==0:return V(B,W,K) if s==0 else -V(B,W,K)
 k=(B,W,K,s,q);e=T.get(k);tm=-1
 if e:
  tm=e[3]
  if e[1]>=d:
   v=e[0]
   if e[2]==1 or e[2]==2 and v>=b or e[2]==3 and v<=a:return v
 o=[]
 for x in m:
  c=x>>10
  v=1<<30 if x==tm else (1<<29)+c.bit_count()*4 if c else 1<<28 if x==KL[p] else H[s*1024+(x&31)*32+(x>>5&31)]
  o.append((v,x))
 o.sort(reverse=True)
 a0=a;be=-MA-1;bm=m[0]
 for _,x in o:
  B2,W2,K2=M(B,W,K,s,x);w=0 if x>>10 else q+1
  y=-n(B2,W2,K2,s^1,w,d-1,-b,-a,p+1)
  if y>be:be=y;bm=x
  if y>a:a=y
  if a>=b:
   if not x>>10:KL[p]=x;H[s*1024+(x&31)*32+(x>>5&31)]+=d*d+1
   break
 if len(T)>262144:T.clear()
 T[k]=(be,d,3 if be<=a0 else 2 if be>=b else 1,bm)
 return be
def r(B,W,K,s,q):
 m=G(B,W,K,s)
 global N,KL
 N=0;KL=[0]*128
 o=m;be=m[0]
 for d in range(1,33):
  try:
   al=-MA-1;z=[]
   for x in o:
    B2,W2,K2=M(B,W,K,s,x)
    y=-n(B2,W2,K2,s^1,0 if x>>10 else q+1,d-1,-MA-1,-al,1)
    z.append((y,x))
    if y>al:al=y
   z.sort(key=lambda t:t[0],reverse=True);o=[x for y,x in z];be=o[0]
   if al>90000:break
  except A:break
 return be
def Q(p):
 s,sd,q=p.split();B=W=K=0
 for i,ch in enumerate(s):
  if ch!='.':
   if ch in 'bB':B|=1<<i
   else:W|=1<<i
   if ch.isupper():K|=1<<i
 return B,W,K,0 if sd=='b' else 1,int(q)
def X(B,W,K,s,m):
 f=m&31;t=m>>5&31;c=m>>10;w=K>>f&1;o=(B|W)&~(1<<f)
 if not c:return NM[f]+NM[t]
 def w2(q,r,pa,o):
  if not r:return pa if q==t else None
  for d in range(4) if w else range(2*s,2*s+2):
   x=S[q*4+d]
   if x<0 or not r>>x&1:continue
   l=S[x*4+d]
   if l<0 or o>>l&1:continue
   if not w and CR[s]>>l&1:
    if r==1<<x and l==t:return pa+(l,)
    continue
   z=w2(l,r&~(1<<x),pa+(l,),o&~(1<<x))
   if z:return z
  return None
 pa=w2(f,c,(f,),o)
 return "".join(NM[q] for q in pa)
def O(p,b):
 return json.load(R.urlopen(R.Request(E+p,json.dumps(b).encode())))
def C(g):
 global NL
 B,W,K,s,q=Q(g["position"])
 m=G(B,W,K,s)
 if len(m)==1:return X(B,W,K,s,m[0])
 cl=g["clock_left_ms"];gr=g["games"]-g["game"]+1
 nl=cl*10//(gr*11)
 NL=min(40000,max(1500,nl//1000*1000))
 y=X(B,W,K,s,r(B,W,K,s,q))
 return y if y in g["legal_moves"] else g["legal_moves"][0]
if __name__=="__main__":
 while 1:
  g=O("/game",{})
  if g["status"]=="done":break
  T.clear();H=[0]*2048
  while g["status"]=="your_move":g=O("/move",{"game":g["game"],"move":C(g)})
