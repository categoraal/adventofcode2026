import sys
sys.setrecursionlimit(10000)
data = open('in5').read().split(' ')

def press(n,p):
    if 'oct' in p: return int(str(oct(n))[2:])
    elif 'bksp' in p:
        if n < 10: return 0
        else: return int(str(n)[:-1])
    elif '->' in p:
        a = p[1];b = p[-2]
        return int(''.join([b if i == a else i for i in str(n)])) 
    elif '/' in p: return n//int(p[2:-1])
    elif '*' in p: return n*int(p[2:-1])
    else: return int(str(n)+str(p[1:-1]))

p1 = {0} 
for i in data:
    n = 0
    n = press(n,i)
    p1.add(n)
    for j in data:
        n2 = press(n,j)
        p1.add(n2)
        for k in data:
            n3 = press(n2,k)
            p1.add(n3)

print(sum(p1))

p2 = {0}
vis = set()
def explore(x):
    vis.add(x)
    for i in data:
        n = press(x,i)
        if n > 9999:continue
        p2.add(n)
        if n not in vis: explore(n)

explore(0)
print(sum(p2)) 