from glob import*
f=glob('/input/*')[0];t=open(f).read().split()[1:];o=''
while t:
 r,w=map(int,t[:2]);w+=1;g='#'*w+'#'.join(t[2:r+2])+'#'*w;t=t[r+2:];s={g.index('S')};v=s;d=0;e=g.index('E')
 while s and e not in s:
  s={j for i in s for j in(i-1,i+1,i-w,i+w)if g[j]>'#'}-v;v|=s;d+=1
 o+=f'{d if s else-1}\n'
open('/output/'+f[7:-2]+'out','w').write(o)
