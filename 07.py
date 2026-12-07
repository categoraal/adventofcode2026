data = [i.split(' ') for i in open('in7').read().strip().split('\n')]
ins = {}
for i in data:
    if 'at' in i:
        a,_,_,xy = i
        ins[a] = (tuple([int(i) for i in xy.split(',')]+['at']))
    if 'from' in i:
        a,_,xy,_,b = i
        ins[a] = tuple([int(i) for i in xy.split(',')]+[b])
    if 'between' in i:
        a,_,_,x,_,y = i
        ins[a] = (x,y,'between')

coords = {}
def follow(x):
    # print(x)
    a,b,c = ins[x]
    if c == 'at':
        coords[x] = (a,b)
        return (a,b)
    elif c == 'between':
        x1,y1 = follow(a)
        x2,y2 = follow(b)
        coords[x]=int((x1+x2)/2),int((y1+y2)/2)
        return (int((x1+x2)/2),int((y1+y2)/2))
    else:
        na,nb = follow(c)
        coords[x] = (a+na,b+nb)
        return (a+na,b+nb)
print(','.join([str(i) for i in follow('SHOVEL')]))

import sympy as sp
eqs = []
names = sorted({w for i in data for w in i if w.isalpha() and w not in ('is','at','between','from','and')})
syms = dict(zip(names,sp.symbols(names)))
for i in data:
    if 'at' in i:
        a,_,_,xy = i
        x,y = [int(i) for i in xy.split(',')]
        eqs.append(sp.Eq(syms[a],x+y*sp.I))
    if 'from' in i:
        a,_,xy,_,b = i
        x,y = [int(i) for i in xy.split(',')]
        eqs.append(sp.Eq(syms[a]-syms[b],x+y*sp.I))
    if 'between' in i:
        a,_,_,x,_,y = i
        eqs.append(sp.Eq(2*syms[a] - syms[x] - syms[y],0))

A,b = sp.linear_eq_to_matrix(eqs,[syms[n] for n in names])
sol,param = A.gauss_jordan_solve(b)
result = dict(zip(names,sol))
print(','.join(str(result['X'])[:-2].split(' + ')))
