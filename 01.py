data = open('in1').read().strip().split('\n')
data = [int(i) for i in data]

cnt = {}
for i in data:
    if i in cnt:
        cnt[i] += 1
    else:
        cnt[i] = 1

cntr = []
for i in cnt:
    cntr.append(cnt[i]) 
cntr.sort()

a1 = a2= 1
for i in cnt:
    if cnt[i] in cntr[-3:]:a1*=i
    if cnt[i] in cntr[:3]:a2*=i

print(a1)
print(a2)