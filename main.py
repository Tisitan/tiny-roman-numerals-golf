dist = {}

for row in range(1,4000):
    int = row*'I'
    for key, number, line in'IXV','XCL','CMD': int = int.replace( key+ key+ key+ key+ key+ key+ key+ key+ key+ key, number).replace( key+ key+ key+ key+ key+ key+ key+ key+ key, key+ number).replace( key+ key+ key+ key+ key, line).replace( key+ key+ key+ key, key+ line)
    dist[str(row)] = int
    dist[int] = row
import glob
for row in glob.glob('/input/*'):
    int = open(row.replace('in','out'),'w')
    for line in open(row):
        if line.strip(): print(dist.get(line.strip(),'INVALID'), file = int)
