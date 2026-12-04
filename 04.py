data = open('in4').read().strip().split('\n')

def match(n):
    for i,j in zip(*n):
        if i != j and j != '?':return 0
    return 1

def solve(ins):
    if set(ins) == set('?'):return 1
    l = list(set(ins))
    l = [i for i in l if i != '?']
    ll = len(ins)
    queue = ['']
    for i in queue:
        for j in l:
            n = i+j 
            f = ll//len(n)
            if match([(f+1)*n,ins]) == 1:return(len(n))
            queue.append(n)

a = 0
for ins in data:
    a += solve(ins)
print(a)

def solveb(x):
    l = len(x)    
    slices = []
    for i in range(6,l):
        slices = [x[j:j+i] for j in range(0,l,i)] 
        t = (list(zip(*slices)))
        f = 0
        for c in t:
            if len(set(c)) == 2 and '?' in c or len(set(c)) == 1:
                f += 1
        if f == len(t):return i

b = solveb(''.join(data))
print(b)