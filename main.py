from glob import *
from json import *
from math import *
from statistics import *
def clean(a):
 return all(y<4*(x or 1) for x,y in zip(a,a[1:]))
def fit(a):
 return linear_regression(range(1-len(a),1),[log(x or 1) for x in a])
for p in glob('/input/*.in'):
 g=[list(x.values()) for x in load(open(p))['games']]
 m=mean([fit(x[-1][-x[-2]:])[0] for x in g if x[-2]>45 and clean(x[-1])] or [0])
 k=2*(m>-.02)+4*(m>-.004)+4*(m>.012)
 r=[]
 for x in g:
  i,*_,v,f,t,n,d=x
  a=d[-n:]
  q=f*t/(v or 1)+.01
  if v<25000 and clean(a):
   if n<6:
    z=5.2-.4*log(q)-.15*log(mean(a) or 1)-.3*(n<2)
   else:
    s,c=fit(a)
    z=log(1e5-v)-c-17*(s-m)/(1+300/len(a)**3)/(1+.42/q)
   r.append((z,i))
 dump([i for z,i in sorted(r)[:k]],open('/output'+p[6:-2]+'out','w'))
