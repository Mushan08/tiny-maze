import os
import re
f,=os.listdir('/input')
for g in re.split(r'\d+ \d+\n',open('/input/'+f).read())[1:]:
    W=g.find('\n')+1;m='#'*W+g+'#'*W
    dist = [-1] * len(m)
    dist[m.find('E')] = 0
    queue = [m.find('E')]
    for node in queue:
        for nxt in node - 1, node + 1, node - W, node + W:
            if m[nxt] > "#" and dist[nxt] == -1:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    print(dist[m.find('S')],file=open('/output/'+f[:-2]+'out','a'))
