data = open('in11').read().strip().split('\n')

acc = 2026 
for line in data:
    # print(line)
    line = line.split(' ') 
    if len(line) == 9 and line[7] == '>':
        if acc > int(line[-1]):
            if line[2] == 'acc': acc += int(line[4]) 
            else: acc = int(line[2]) - acc
    elif len(line) == 9 and line[7] == '<':
        if acc < int(line[-1]):
            if line[2] == 'acc': acc += int(line[4]) 
            else: acc = int(line[2]) - acc
    else:
        if line[2] == 'acc': acc += int(line[4]) 
        else: acc = int(line[2]) - acc
print(acc)

def backtrack(l,r,ins):
    res = []
    #simple cases
    if len(ins) == 5 and ins[2] == 'acc': res = [(l-int(ins[-1]),r-int(ins[-1]))]#;print('simple',res)
    elif len(ins) == 5 and ins[4] == 'acc': res = [(int(ins[2])-l,int(ins[2])-r)]#;print('simple',res)
    #if cases
    else:
        n = int(ins[-1])
        if ins[2] == 'acc': #add case
            nl,nr = (l-int(ins[4]),r-int(ins[4]))
            if '<' in ins:
                if n <= r: 
                    res.append((max(n,l),r)) #part that doesn't meet acc < n
                if nl < n: 
                    res.append((nl,min(nr,n-1))) 
            if '>' in ins:
                if l <= n: 
                    res.append((l,min(n,r))) #part that doesn't meet acc > n
                if nr > n: 
                    res.append((max(nl,n+1),nr))
        if ins[4] == 'acc': #sub case
            nl,nr = (int(ins[2])-l,int(ins[2])-r)
            if '<' in ins:
                if n <= r: 
                    res.append((max(n,l),r))#part that doesn't meet acc < n
                if nl < n: 
                    res.append((nl,min(nr,n-1))) 
            if '>' in ins:
                if l <= n: 
                    res.append((l,min(r,n)))#part that doesn't meet acc > n
                if nr > n: 
                    res.append((max(nl,n+1),nr))
  
    res = [(sorted([a,b])) for a,b in res]
    return res

def overlap(rs):
    res = []
    for l,h in sorted(rs):
        if res and l <= res[-1][1] + 1:
            res[-1] = (res[-1][0],max(res[-1][1],h))
        else:
            res.append((l,h))
    return res

ns = [(2026,2026)]
for line in data[::-1]:
    line = line.split(' ')
    res = []
    for n in list(ns):
        l,r = n
        res += backtrack(l,r,line)
    ns = res
    ns = overlap(ns)

p2 = 0
for l,r in ns:
    p2 += r-l+1
print(p2)

# #range(0,n+1)
# def backtrack(n,ins):
#     res = []
#     if len(ins) == 9 and line[7] == '>':
#         # if acc > int(ins[-1]):
#         if n <= int(ins[-1]):res.append(n)
#         if ins[2] == 'acc':
#             y = n - int(ins[4])
#             if y > int(ins[-1]): res.append(y)
#         if ins[4] == 'acc':
#             y = int(ins[2])-n
#             if y > int(ins[-1]): res.append(y)
#     elif len(line) == 9 and line[7] == '<':
#         if n >= int(ins[-1]):res.append(n)
#         if ins[2] == 'acc':
#             y = n - int(ins[4])
#             if y < int(ins[-1]): res.append(y)
#         if ins[4] == 'acc':
#             y = int(ins[2])-n
#             if y < int(ins[-1]): res.append(y)
#     else:
#         if ins[2] == 'acc': res.append(n-int(ins[4]))
#         else: res.append(int(ins[2])-n)
#     return  res
#     print(r,l)

# ns = [2026]
# for line in data[::-1]:
#     print(line)
#     line = line.split(' ')
#     res = []
#     for n in list(ns):
#         # print(n)
#         res += backtrack(n,line)
#         # print(res)
#     ns = set(res)
#     print(sorted(list(ns)))
    # print(len(ns))