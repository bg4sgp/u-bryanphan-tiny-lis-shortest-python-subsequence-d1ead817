from bisect import*
from os import environ,listdir
g=environ.get
D=g('MAKEFUN_INPUT_DIR','/input')
f=listdir(D)[0]
a=map(int,open(D+'/'+f).read().split())
o=[]
for _ in range(next(a)):
 d=[]
 for _ in range(next(a)):
  j=bisect_left(d,x:=next(a));d[j:j+1]=[x]
 o+=len(d),
print('\n'.join(map(str,o)),file=open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w'))
