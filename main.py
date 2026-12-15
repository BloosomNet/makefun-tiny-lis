import bisect,glob
p,=glob.glob('/i*/*')
next(a:=map(int,open(p).read().split()))
for n in a:
 d=[]
 while n:n-=1;x=next(a);d[(j:=bisect.bisect(d,x-1)):j+1]=x,
 print(len(d),file=open(f'/output/{p[7:-2]}out','a'))