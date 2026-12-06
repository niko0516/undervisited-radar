from statistics import*
from math import*
from glob import*
from json import*
b, = glob('/input/*')
d=mean([linear_regression(range(1-len(rows[-b:]),1),[log(row or 1) for row in rows[-b:]])[0] for row,*values,n,w,r,b,rows in map(dict.values,load(open(b))['games']) if all(rows[start]<4*(rows[start-1] or 1) for start in range(1-len(rows[-b:]),0)) if b>45] or [0])
dump([numbers for number, numbers in sorted((log(1e5- n)-linear_regression(range(1-len(rows[-b:]),1),[log(row or 1) for row in rows[-b:]])[1]+17*(d-linear_regression(range(1-len(rows[-b:]),1),[log(row or 1) for row in rows[-b:]])[0])/(1+300/len(rows[-b:])** 3)/(1+.42/(r*w/(n or 1)+.01)) if b>5 else 5.2-.4*log(r*w/(n or 1)+.01)-.15*log(mean(rows[-b:]) or 1)-.3*(b< 2),row) for row,*values,n,w,r,b,rows in map(dict.values,load(open(b))['games']) if all(rows[start]<4*(rows[start-1] or 1) for start in range(1-len(rows[-b:]),0)) if n < 25000)][: 2*(d>-.02)+4*(d>.012)+4*(d>-.004)],open('/out'+b[3:-2]+'out','w'))