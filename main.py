import json as j,os,random,sys,urllib.request as R
u=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
K=random.Random(7)
Z=[[K.getrandbits(64) for _ in range(5)] for _ in range(32)]
V=[[0]*32 for _ in range(5)]
S=[];B=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;S.append(F[f]+str(r+1))
 V[3][i]=100+5*r+(6 if r==0 else 0);V[1][i]=-100-5*(7-r)-(6 if r==7 else 0)
 V[4][i]=200+(2 if 2<=f<=5 else 0)+(1 if 2<=r<=5 else 0);V[0][i]=-V[4][i]
 L=[]
 for d,e in((-1,-1),(-1,1),(1,-1),(1,1)):
  a=r+d;g=f+e;c=r+2*d;h=f+2*e
  if 0<=a<8 and 0<=g<8:L.append((a*4+(g-a%2)//2,c*4+(h-c%2)//2 if 0<=c<8 and 0<=h<8 else -1,d))
 B.append(L)
MP={"b":1,"B":2,"w":-1,"W":-2,".":0}
W=[0,0,24];N=0;L=25000;T={};Y=[[0,0] for _ in range(13)];H=[[0]*32 for _ in range(32)]
class X(Exception):pass
def P(p,y):
 q=R.Request(u+p,data=j.dumps(y).encode(),headers={"content-type":"application/json"})
 with R.urlopen(q) as r:return j.load(r)
def J(b,s,i,v,q,t,k,o):
 f=0
 for a,l,d in B[i]:
  if l>=0 and not b[l] and b[a]*s<0 and (abs(v)==2 or d==s):
   c=b[a];b[a]=0;b[i]=0;b[l]=v;w=t+((a,c),)
   if abs(v)==1 and l//4==(7 if s>0 else 0):o.append((-5-sum(25 if abs(x)==2 else 10 for _,x in w),q+(l,),w));f=1
   elif J(b,s,l,v,q+(l,),w,k+1,o):f=1
   b[a]=c;b[i]=v;b[l]=0
 if not f and k:o.append((-sum(25 if abs(x)==2 else 10 for _,x in t),q,t));return 1
 return f
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:J(b,s,i,p,(i,),(),0,c)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for a,l,d in B[i]:
    if not b[a] and (abs(p)==2 or d==s):o.append((-5 if abs(p)==1 and a//4==(7 if s>0 else 0) else 0,(i,a),()))
 return o
def D(b,m,s):
 _,q,t=m;v=b[q[0]];b[q[0]]=0;W[0]-=V[v+2][q[0]];W[1]^=Z[q[0]][v+2]
 for a,c in t:b[a]=0;W[0]-=V[c+2][a];W[1]^=Z[a][c+2]
 W[2]-=len(t)
 n=2*s if abs(v)==1 and q[-1]//4==(7 if s>0 else 0) else v
 b[q[-1]]=n;W[0]+=V[n+2][q[-1]];W[1]^=Z[q[-1]][n+2];return v
def U(b,m,s,v):
 _,q,t=m;n=b[q[-1]];b[q[-1]]=0;W[0]-=V[n+2][q[-1]];W[1]^=Z[q[-1]][n+2]
 for a,c in t:b[a]=c;W[0]+=V[c+2][a];W[1]^=Z[a][c+2]
 W[2]+=len(t)
 b[q[0]]=v;W[0]+=V[v+2][q[0]];W[1]^=Z[q[0]][v+2]
def E(s):
 v=W[0]*s
 if v>0:v+=v*(24-W[2])//64
 return v
def O(m,t,k):
 m.sort(key=lambda z:(0 if z==t else 1 if z in k else 2,0 if z[2] else 1,z[0]-min(H[z[1][0]][z[1][-1]]//64,24)))
def Q(b,s,a,e,m=None):
 global N;N+=1
 if N>L:raise X
 v=E(s)
 if v>=e:return e
 if v>a:a=v
 if m is None:
  m=[]
  for i,p in enumerate(b):
   if p*s>0:J(b,s,i,p,(i,),(),0,m)
 elif not m[0][2]:return a
 m.sort()
 for z in m:
  p=D(b,z,s);u=-Q(b,-s,-e,-a);U(b,z,s,p)
  if u>=e:return e
  if u>a:a=u
 return a
def A(b,s,d,a,e):
 global N;N+=1
 if N>L:raise X
 k=(W[1],s);y=T.get(k);t=None
 if y and y[0]>=d:
  if y[2]==0:return y[1]
  if y[2]==1:a=max(a,y[1])
  elif y[2]==2:e=min(e,y[1])
  if a>=e:return y[1]
  t=y[3]
 m=G(b,s)
 if not m:return -10000-d
 if d==0:
  if not m[0][2]:return E(s)
  return Q(b,s,a,e,m)
 kl=Y[d];O(m,t,kl)
 r=-99999;w=m[0];a0=a
 for z in m:
  v=D(b,z,s);u=-A(b,-s,d-1,-e,-a);U(b,z,s,v)
  if u>r:r=u;w=z
  a=max(a,u)
  if a>=e:
   if not z[2]:kl[1]=kl[0];kl[0]=z;H[z[1][0]][z[1][-1]]+=d*d
   break
 T[k]=(d,r,0 if a0<r<e else 1 if r>=e else 2,w)
 if len(T)>300000:T.clear()
 return r
def C(g):
 global N
 p=g["position"].split();b=[MP[c] for c in p[0]];s=1 if p[1]=="b" else -1
 W[0]=0;W[1]=0;W[2]=0
 for i,x in enumerate(b):
  if x:W[0]+=V[x+2][i];W[1]^=Z[i][x+2];W[2]+=1
 m=G(b,s)
 if len(m)==1:return "".join(S[i] for i in m[0][1])
 w=m[0];N=0
 try:
  for d in range(1,13):
   t=T.get((W[1],s));O(m,t[3] if t else None,[])
   a=-99999;r=-99999
   for z in m:
    v=D(b,z,s);u=-A(b,-s,d-1,-99999,-a);U(b,z,s,v)
    if u>r:r=u;w=z
    a=max(a,u)
 except X:pass
 return "".join(S[i] for i in w[1])
while 1:
 try:g=P("/game",{})
 except Exception as e:print("game error",e,file=sys.stderr);break
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:g=P("/move",{"game":g["game"],"move":C(g)})
  except Exception as e:
   print("move failed",e,file=sys.stderr)
   try:g=P("/resign",{"game":g["game"]})
   except Exception:break
