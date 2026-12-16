import os,sys,glob
def S(d):
 a=d.split()or'0';o='';i=1
 for _ in range(int(a[0])):
  R,C=map(int,a[i:i+2]);i+=2;W=C+1
  g='#'*(W+1)+'#'.join(a[i:i+R])+'#'*(W+1);i+=R
  s=g.find('S');e=g.find('E');v={s};f=[s];k=0
  while f and e not in f:
   f=[q for p in f for q in(p-1,p+1,p-W,p+W)if g[q]!='#'and q not in v and not v.add(q)];k+=1
  o+=f'{k if f else-1}\n'
 return o[:-1]
F=glob.glob((I:=os.getenv('MAKEFUN_INPUT_DIR','/input'))+'/*.in')
if F:
 O=os.getenv('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(O,511,1)
 for f in F:open(f'{O}/{f[len(I)+1:-3]}.out','w').write(S(open(f).read())+'\n')
else:print(S(sys.stdin.read()))
