import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
NM=["abcdefgh"[(q&3)*2+(q>>2&1)]+str(q//4+1)for q in range(32)]
ST=[-1]*128;JP=[-1]*128;MP=[0]*32;KP=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);MP[q]=[0,0,2,4,7,11,16,0][r]+3*(1<r<6 and 1<f<6)-(f in(0,7))+(r==0)*((f in(2,6))*8+(f==4)*4);KP[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d,(a,b) in enumerate(((-1,-1),(-1,1),(1,-1),(1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:ST[q*4+d]=x*4+(y>>1)
  x=r+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:JP[q*4+d]=x*4+(y>>1)
M=100000;TT={};HI=[0]*2048;KI=[0]*256;N=[0];L=[0]
class A(Exception):pass
def ev(B,W,K,sd):
 s=t=n=0;b=B
 while b:
  q=(b&-b).bit_length()-1;b&=b-1;n+=1
  if K>>q&1:s+=130+KP[q];t+=130
  else:s+=100+MP[q];t+=100
 w=W
 while w:
  q=(w&-w).bit_length()-1;w&=w-1;n+=1
  if K>>q&1:s-=130+KP[31-q];t-=130
  else:s-=100+MP[31-q];t-=100
 return(s+int(t*(24-n)/96))*(1-2*sd)
def ju(q,kg,oc,th,tk,pa,ms,cs,ps,cr,d0):
 an=False
 for d in range(4)if kg else range(d0,d0+2):
  ld=JP[q*4+d]
  if ld<0 or oc>>ld&1:continue
  md=ST[q*4+d]
  if not th>>md&1:continue
  an=True;nt=tk|1<<md
  if not kg and cr>>ld&1:ms.append(pa[0]|ld<<5|1024);cs.append(nt);ps.append(pa+(ld,))
  else:ju(ld,kg,oc&~(1<<md),th&~(1<<md),nt,pa+(ld,),ms,cs,ps,cr,d0)
 if not an and tk:ms.append(pa[0]|q<<5);cs.append(tk);ps.append(pa)
def gen(B,W,K,sd):
 us=(B,W)[sd];th=(W,B)[sd];oc=B|W;cr=15<<28*(1-sd);ms=[];cs=[];ps=[];v=us
 while v:
  q=(v&-v).bit_length()-1;v&=v-1;ju(q,K>>q&1,oc&~(1<<q),th,0,(q,),ms,cs,ps,cr,2-2*sd)
 if ms:return ms,cs,ps
 d0=2-2*sd;v=us
 while v:
  q=(v&-v).bit_length()-1;v&=v-1;kg=K>>q&1
  for d in range(4)if kg else range(d0,d0+2):
   t=ST[q*4+d]
   if t>=0 and not oc>>t&1:ms.append(q|t<<5|(1024 if not kg and cr>>t&1 else 0));cs.append(0);ps.append((q,t))
 return ms,cs,ps
def ap(B,W,K,sd,m,c):
 f=m&31;t=m>>5&31;cr=m>>10;wk=K>>f&1
 if sd==0:B2=(B^(1<<f))|(1<<t);W2=W&~c
 else:W2=(W^(1<<f))|(1<<t);B2=B&~c
 K2=K&~c
 if wk:K2^=(1<<f)|(1<<t)
 elif cr:K2|=1<<t
 return B2,W2,K2
def neg(B,W,K,sd,qu,pl,dp,a,b,gp):
 N[0]+=1
 if L[0]and N[0]>L[0]:raise A
 if qu>=40 or gp>=400:return 0
 ms,cs,ps=gen(B,W,K,sd);n=len(ms)
 if n==0:return-M+pl
 cp=cs[0]!=0
 if pl>=96 or dp<=0 and not cp:return ev(B,W,K,sd)
 if dp<0:dp=0
 k=B|W<<32|K<<64|sd<<96|qu<<97;e=TT.get(k);tm=-1;tc=0
 if e and e[1]>=dp:
  s=e[0]+(pl if e[0]>M-200 else-pl if e[0]<-M+200 else 0)
  if e[2]==0 or e[2]==2 and s>=b or e[2]==1 and s<=a:return s
  tm=e[3];tc=e[4]
 od=sorted(((6*M if m==tm and c==tc else 5*M+(c.bit_count()*4+(c&K).bit_count())*2+(m>>10)if c else 4*M if m>>10 else 3*M+1 if m==KI[pl*2]and not c else 3*M if m==KI[pl*2+1]and not c else HI[sd*1024+(m&1023)],m,c)for m,c in zip(ms,cs)),reverse=True);a0=a;be=-M-1;bm=ms[0];bc=cs[0]
 for _,m,c in od:
  B2,W2,K2=ap(B,W,K,sd,m,c)
  s=-neg(B2,W2,K2,sd^1,0 if c else qu+1,pl+1,dp-1,-b,-a,gp+1)
  if s>be:be=s;bm=m;bc=c
  if s>a:a=s
  if a>=b:
   if not c and not m>>10:
    if KI[pl*2]!=m:KI[pl*2+1]=KI[pl*2];KI[pl*2]=m
    HI[sd*1024+(m&1023)]+=dp*dp+1
   break
 if len(TT)>3e5:TT.clear()
 TT[k]=(be-(pl if be>M-200 else-pl if be<-M+200 else 0),dp,(be<=a0)+2*(be>=b),bm,bc)
 return be
def root(B,W,K,sd,qu,gp):
 ms,cs,ps=gen(B,W,K,sd);n=len(ms)
 if n==1:return ps[0]
 od=list(range(n));be=0;bs=-M-1;sc=[0]*n
 for d in range(1,21):
  L[0]=0 if d==1 else 7500;N[0]=0;a=-M-1
  try:
   for j in od:
    m=ms[j];c=cs[j];B2,W2,K2=ap(B,W,K,sd,m,c)
    sc[j]=-neg(B2,W2,K2,sd^1,0 if c else qu+1,1,d-1,-M-1,-a,gp+1)
    if sc[j]>a:a=sc[j]
   od.sort(key=lambda j:-sc[j]);be=od[0];bs=sc[be]
   if bs>=M-200:break
  except A:break
 return ps[be]
def post(p,b):
 q=u.Request(U+p,json.dumps(b).encode())
 return json.load(u.urlopen(q))
while(g:=post("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  s=g["position"].split();B=W=K=0
  for i,ch in enumerate(s[0]):
   if ch in"bB":B|=1<<i
   if ch in"wW":W|=1<<i
   if ch in"BW":K|=1<<i
  mv="".join(NM[q]for q in root(B,W,K,s[1]!="b",int(s[2]),g["plies"]))
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
