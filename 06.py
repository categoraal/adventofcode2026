data = open('in6').read().strip().split('\n')

graph = {}
for i in data:
    a,b = i.split('-')
    b = b.split(',')
    a = int(a);b = [int(i) for i in b]
    for n in b:
        if a in graph: graph[a].append(n)
        else: graph[a] = [n]
    for n in b:
        if n in graph: graph[n].append(a)
        else: graph[n] = [a]

corners = [i for i in graph if len(graph[i]) == 2]

def gen_dist(x):
    queue = [x]
    dist = {x:0}
    for i in queue:
        d = dist[i] 
        for nx in graph[i]:
            if nx not in dist:
                dist[nx] = d+1
                queue.append(nx)
    return dist
cornermaps = [gen_dist(i) for i in corners]

middle_sets = [[j  for j in i if i[j] == 40] for i in cornermaps]
middle_sets = [set(i) for i in middle_sets]
center = list(set.intersection(*middle_sets))[0]
print(center)

points = {1:(47,30),2:(29,59),3:(56,35)}
def circle(x,y,d):
    l = []
    for a in range(-d-1,d+1,1):
        for b in range(-d-1,d+1,1):
            if abs(a)+abs(b) == d: l.append((x+a,y+b))
    return set(l)

def findpoint(p):
    dists = gen_dist(p)
    res = []
    for i in points:
        a,b = points[i]
        res.append(circle(a,b,dists[i]))
    return list(set.intersection(*res))

for i in range(4,100):
    if len(findpoint(i)) == 1:
        points[i] = findpoint(i)[0]
        break

p2 = findpoint(2026)[0]
print(str(p2[0])+','+str(p2[1]))