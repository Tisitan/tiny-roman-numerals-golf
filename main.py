dist = {}
for row in range(1,4000):
    node = row*'I'
    for number, name, n in'XVI','CLX','MDC': node = node.replace( n+ n+ n+ n+ n+ n+ n+ n+ n+ n, number).replace( n+ n+ n+ n+ n+ n+ n+ n+ n, n+ number).replace( n+ n+ n+ n+ n, name).replace( n+ n+ n+ n, n+ name)
    dist[str(row)] = node
    dist[node] = row
import os
for row in os.scandir('/input'):
    node = open(row.path.replace('in','out'),'w')
    for row in open(row):
        if row.strip(): print(dist.get(row.strip(),'INVALID'), file = node)
