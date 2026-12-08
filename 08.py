data = open('in8').read().strip().split('\n')
seed = data[0].split(' ')[-1]
ps = int(data[1].split(' ')[-1])
pl = int(data[2].split(' ')[-1])

step = 0
while len(seed) < ps+pl:
    rl = []
    for i in seed[step:step+step+1]: rl.append(i)
    for i in rl[::-1]: seed += i
    step += 1

print(seed[ps-1:ps+pl-1])

ps += 100000000000000
seed = data[0].split(' ')[-1]

def backtrack(idx,seed):
    while idx > len(seed):
        idx -= len(seed)
        inv = int(((8*idx+1)**0.5-1)//2 + (((8*idx+1)**0.5-1)%2>0))
        tri = int(inv*(inv+1)//2)
        idx = tri-idx+inv
    return seed[idx-1] 
    
print(''.join([backtrack(i,seed) for i in range(ps,ps+pl)]))