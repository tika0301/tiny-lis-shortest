from bisect import*
from glob import*
f=glob('/input/*')[0];a=map(int,open(f).read().split());next(a);o=''
for n in a:
 t=[]
 for x in[next(a)for _ in[0]*n]:
  i=bisect_left(t,x);t[i:i+1]=x,
 o+=f'{len(t)}\n'
open('/output/'+f[7:-2]+'out','w').write(o)
