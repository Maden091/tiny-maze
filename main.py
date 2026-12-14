import os
f=os.listdir('/input')[0]
t=open('/input/'+f).read().split()
o=[];i=1
while i<len(t):
 R,C=int(t[i]),int(t[i+1]);g='#'.join(t[i+2:i+2+R]);i+=R+2;W=C+1
 q=[g.index('S')];e=g.index('E');d={q[0]:0}
 for p in q:
  for n in(p-W,p+W,p-1,p+1):
   if 0<=n<len(g)and g[n]!='#'and n not in d:d[n]=d[p]+1;q+=[n]
 o+=str(d.get(e,-1)),
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o))
