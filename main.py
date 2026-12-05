from math import*
from json import*
from glob import*
from statistics import*
for a in glob('/input/*.in'):
 f=0
 for o in 0,1:
  y=[];w=[]
  for s in load(open(a))['games']:
   d=s['days_since_release'];e=s['daily_visits'][-d:];n=s['visits']
   if d>5 and any(j>=4*max(m,1) for m,j in zip(e,e[1:])):continue
   g,t=linear_regression(range(1-len(e),1),[log(max(m,1)) for m in e]) if len(e)>1 else (0,log(max(sum(e),1)))
   if d>45:w+=[g]
   if n<25000:
    b=s['favorites']*s['avg_session_min']/max(n,1)+.01
    y+=[(5.2-.4*log(b)-.3*(d<2)-.15*log(max(sum(e)/max(len(e),1),1)) if d<6 else log(1e5-n)-t-17*(g-f)/(1+300/max(len(e),1)**3)/(1+.42/b),s['id'])]
  f=mean(w or [0])
 dump([l for o,l in sorted(y)[:2*(f>-.02)+4*(f>-.004)+4*(f>.012)]],open('/output/'+a[7:-2]+'out','w'))