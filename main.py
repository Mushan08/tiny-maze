import os
g=os.getenv
d,o=g('MAKEFUN_INPUT_DIR'),g('MAKEFUN_OUTPUT_DIR')
f,=os.listdir(d)
L=open(d+'/'+f).read().split()
r=[];i=1
while L[i:]:
 R,C=map(int,L[i:i+2]);W=C+1;i+=2
 m='#'*W+'\n'.join(L[i:i+R])+'#'*W;i+=R
 S,T=map(m.index,'SE');v=q={S};n=0
 while q and T not in v:
  q={p+x for p in q for x in(-1,1,-W,W)if m[p+x]>'#'}-v;v=v|q;n+=1
 r+=[n if T in v else-1]
print(*r,sep='\n',file=open(o+'/'+f[:-2]+'out','w'))
