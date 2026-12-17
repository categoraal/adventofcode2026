data = open('in10').read().strip().split('\n\n')

def solve(x):
    res = []
    x = x.split('\n')
    ds = ((1,0),(0,1),(-1,0),(0,-1)) 
    graph = {(i,k):c  for i,line in enumerate(x) for k,c in enumerate(line)}
    starts = [i for i in graph if graph[i] == '@'] 
    for s in starts:
        queue = [s]
        dist = {s:0}
        for i in queue:
            a,b = i
            d = dist[(a,b)]
            for da,db in ds:
                na,nb = (a+da,b+db)
                if (na,nb) not in dist and graph[na,nb] == '.':
                    queue.append((na,nb)) 
                    dist[(na,nb)] = d+1
                if  graph[na,nb] == 'S':
                    dist[(na,nb)] = d + 1
                    res.append(d+1)
    return sum(res)

p1 = eval('*'.join([str(solve(r)) for r in data]))
print(p1)


import heapq

def constructgraph(mm):
    graph = {}
    starts = [] 
    ends = []
    queue = []
    for idy,line in enumerate(mm):
        for idx,x in enumerate(line):
            if x == '@': starts.append((idy,idx))
            if x == 'S': ends.append((idy,idx));queue.append((idy,idx))
            graph[(idy,idx)] = x
    dg = {end:0 for end in ends}
    ds = ((1,0),(0,1),(-1,0),(0,-1))
    for p in ends:
        idy,idx = p
        d = dg[(idy,idx)] 
        for dr in ds:
            dy,dx = dr
            nc = graph[(idy+dy,idx+dx)]
            if (idy+dy,idx+dx) not in ends and nc != '#':
                ends.append((idy+dy,idx+dx))
                dg[(idy+dy,idx+dx)] = d+1
    return dg,starts,queue,graph

def route(mm):
    ds = ((1,0),(0,1),(-1,0),(0,-1))
    best = float('inf')
    dg,px,fx,graph= constructgraph(mm)
    fx = tuple(fx)
    dis=[dg[i] for i in px]  
    queue = [(max(dis),0,tuple(px))] #prio, distance, position
    heapq.heapify(queue)
    state = {tuple(px):0}
    while len(queue) > 0:
        prio,n,px = heapq.heappop(queue)
        if prio >= best: break
        if n > state[px]: continue
        n += 1
        for dy,dx in ds:
            npx = []
            for idy,idx in px:
                ny,nx = (idy+dy,idx+dx)
                np = (ny,nx) if graph[(ny,nx)] != '#' else (idy,idx) 
                npx.append(np)
            npx = tuple(npx) 
            if npx == fx: 
                best = min(best,n)
                continue
            if n < state.get(npx,float('inf')):
                state[npx] = n
                dis = max([dg[i] for i in npx])
                prio = n + dis
                heapq.heappush(queue,(prio,n,npx))
    return best
        
p2 = []
for i in data:
    p2.append(route(i.split()))

print(eval('*'.join([str(i) for i in p2])))