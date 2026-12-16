import os,glob
def S(d):
 a=d.split()or'0';o='';i=1
 for _ in range(int(a[0])):
  R,C=map(int,a[i:i+2]);i+=2;W=C+1
  g='#'.join(['#'*W]+a[i:i+R]+['#'*W]);i+=R
  s,e=g.find('S'),g.find('E');v={s};f=[s];k=0
  while f and e not in f:
   f=[q for p in f for q in(p-1,p+1,p-W,p+W)if g[q]!='#'and q not in v and not v.add(q)];k+=1
  o+=f'{k if f else-1}\n'
 return o[:-1]
I,O=[os.getenv('MAKEFUN_'+x+'_DIR','/'+x.lower())for x in('INPUT','OUTPUT')]
if F:=glob.glob(I+'/*.in'):
 os.makedirs(O,511,1)
 for f in F:open(O+f[len(I):-3]+'.out','w').write(S(open(f).read())+'\n')
elif I=='/input':print(S(open(0).read()))
