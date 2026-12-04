import json,math,os,statistics as S
M=S.median
def act(v):
 if not v:return []
 n=len(v);g=sorted(math.log10(max(x,1e-9)) for x in v);d=M(g);w=10**d;c=[]
 b=None
 for j in range(n-1):
  if g[j+1]>=d:break
  if b is None or g[j+1]-g[j]>b[0]:b=(g[j+1]-g[j],j)
 if b and b[0]>.35 and 10**g[b[1]]<.35*w:c.append(10**((g[b[1]]+g[b[1]+1])/2))
 q=sorted(v)[max(0,int(.05*n))]
 if q<.25*w:c.append(3*q)
 return [i for i,x in enumerate(v) if x>min(c)] if c else list(range(n))
def solve(t,v):
 y=[math.log10(max(x,1e-9)) for x in v];A=act(v)
 T=[t[i] for i in A];Y=[y[i] for i in A];m=len(A)
 if m==0:return "insufficient_data",None
 if m<15 or T[-1]-T[0]<14:return "insufficient_data",None
 s=[M(Y[max(0,i-1):i+2]) for i in range(m)]
 z=max(M([abs(s[i+1]-s[i]) for i in range(m-1)])*1.05,.005)
 p=[0.0]
 for a in s:p.append(p[-1]+a)
 B=None
 for k in range(6,m-6):
  if T[k-1]-T[0]<10 or T[-1]-T[k]<14:continue
  a=p[k]/k;b=(p[m]-p[k])/(m-k);d=b-a;e=abs(d)*math.sqrt(k*(m-k)/m)
  if B is None or e>B[0]:B=(e,k,a,b,d)
 _,k,m1,m2,d=B
 sg=d>.05 and d/(z*math.sqrt(1/k+1/(m-k)))>20
 b0=M(s[:max(6,m//2)]);th=b0+max(.08,3*z);e=m-1
 while e>=0 and s[e]>th:e-=1
 c=m-1-e;ct=False
 if 2<=c<=5:
  u=s[e+1:]
  if u[-1]>=u[0]-.05 and M(u)>(max(s[:e+1]) if e>=0 else b0)+.05 and T[-1]-(T[e]+T[e+1])/2<7:ct=True
 if ct:
  n2=e+1
  if n2<15:return "insufficient_data",None
  q=[0.0]
  for a in s[:n2]:q.append(q[-1]+a)
  B2=None
  for k2 in range(6,n2-6):
   if T[k2-1]-T[0]<10 or T[n2-1]-T[k2]<14:continue
   a=q[k2]/k2;b=(q[n2]-q[k2])/(n2-k2);dd=b-a;ee=abs(dd)*math.sqrt(k2*(n2-k2)/n2)
   if B2 is None or ee>B2[0]:B2=(ee,k2,a,b,dd)
  if not(B2 and B2[4]>.05 and B2[4]/(z*math.sqrt(1/B2[1]+1/(n2-B2[1])))>20):return "insufficient_data",None
 if not sg:
  bq=sorted(s)[max(0,m//5)];t3=bq+.15;i=0;bp=None
  while i<m:
   if s[i]>t3:
    j=i
    while j+1<m and s[j+1]>t3:j+=1
    if j-i+1>=3 and T[j]-T[i]>=3:
     r=j+1;cn=0;t0=t1=None
     while r<m and cn<3:
      if s[r]<=bq+.08:
       cn+=1
       if t0 is None:t0=T[r]
       t1=T[r]
      r+=1
     if cn>=3 and t1-t0>=3:
      sc=(M(s[i:j+1])-bq)*math.sqrt(j-i+1)
      if bp is None or sc>bp[0]:bp=(sc,i,j)
    i=j+1
   else:i+=1
  if bp:return "spike_recovery",(T[bp[1]-1]+T[bp[1]])/2 if bp[1]>0 else T[bp[1]]
  return "no_change",None
 b=M(s[:max(6,k//2)]);po=s[k:];np=len(po);pk=max(po);en=M(po[2*np//3:]) if np>=3 else po[-1]
 rc=(pk-en)/(pk-m1) if pk>m1 else 0
 tb=sum(T[k:])/np;yb=sum(po)/np
 sl=sum((a-tb)*(c-yb) for a,c in zip(T[k:],po))/sum((a-tb)**2 for a in T[k:])
 f3=M(po[:max(1,np//3)])
 lab="spike_recovery" if rc>.5 else "sustained_rise" if sl>.004 or en-f3>.12 else "step_stable"
 lo=max(0,k-10);hi=min(m-2,k+10)
 jm=max(range(lo,hi+1),key=lambda j:s[j+1]-s[j])
 if s[jm+1]-s[jm]>.45*d:on=(T[jm]+T[jm+1])/2
 else:
  th2=b+.1*d;j=k-1
  while j>2 and sum(s[j-2:j+1])/3>th2:j-=1
  on=(T[j]+T[j+1])/2
 return lab,on
def main():
 I=os.environ.get("MAKEFUN_INPUT_DIR","/input");O=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
 f=sorted([x for x in os.listdir(I) if x.endswith(".in")]) if os.path.isdir(I) else []
 if f:
  os.makedirs(O,exist_ok=True)
  for x in f:
   d=json.load(open(os.path.join(I,x)))
   lab,on=solve(d["timestamps"],d["values"])
   json.dump({"label":lab,"onset_time":on},open(os.path.join(O,x[:-3]+".out"),"w"))
 else:
  d=json.loads(input())
  lab,on=solve(d["timestamps"],d["values"])
  print(json.dumps({"label":lab,"onset_time":on}))
if __name__=="__main__":main()
