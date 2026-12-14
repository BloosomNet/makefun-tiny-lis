from bisect import*
from glob import*
p=glob('/input/*')[0]
a=map(int,open(p,'rb').read().split());next(a)
o=''
for n in a:
 d=[]
 for x in map(next,[a]*n):
  j=bisect_left(d,x);d[j:j+1]=x,
 o+=f'{len(d)}\n'
open('/output/'+p[7:-2]+'out','w').write(o)