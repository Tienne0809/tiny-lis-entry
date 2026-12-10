import os
from bisect import*
a=[*map(int,open('/input/'+(i:=os.listdir('/input')[0])).read().split())]
p=1;o=[]
for _ in range(a[0]):
 n=a[p];p+=1;d=[]
 for v in a[p:p+n]:
  j=bisect_left(d,v);d[j:j+1]=[v]
 o.append(str(len(d)));p+=n
open('/output/'+i[:-2]+'out','w').write('\n'.join(o)+'\n')
