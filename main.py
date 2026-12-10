from bisect import*;import glob
f=glob.glob('/input/*')[0]
a=map(int,open(f).read().split())
s=''
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):
  x=next(a);j=bisect_left(t,x);t[j:j+1]=x,
 s+=f'{len(t)}\n'
open('/output'+f[6:-3]+'.out','w').write(s)