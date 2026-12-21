import os
counts = {}

for n in range(1,4000):
    value = n*'I'
    for number, next, name in'IVX XLC CDM'.split(): value = value.replace(number+number+number+number+number, next).replace(next+next, name).replace(next+number+number+number+number, number+name).replace(number+number+number+number, number+next)
    counts[value] = n
    counts[str(n)] = value
for n in os.listdir('/input'):
    value = open('/output/'+n [: -2]+'out','w')
    for name in open('/input/'+n):
        if name.strip(): print(counts.get(name.strip(),'INVALID'), file = value)
