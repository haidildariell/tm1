from glob import*;f=glob('/input/*')[0]
t=open(f).read().split()[:0:-1];o='';p=t.pop
while t:
 R=int(p());W=int(p())+1;g='#'*W+'#'.join(p()for _ in range(R))+'#'*W;q=[g.find('S')];d={q[0]:0}
 for x in q:
  for y in(x+1,x-1,x+W,x-W):
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=[y]
 o+=f"{d.get(g.find('E'),-1)}\n"
open(f"/output/{f[7:-3]}.out",'w').write(o)
