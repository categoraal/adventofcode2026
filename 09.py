data = open('in9').read().strip().split('\n')

graph = {}
for idy,line in enumerate(data):
    for idx,c in enumerate(line):
        graph[(idx,idy)] = c

ndots = sum([1 for i in graph if graph[i] == '.'])

drs = ((1,0),(0,1),(-1,0),(0,-1)) #>v<^
rp = {'..##':'F',
      '.#.#':'-',
      '.##.':'L',
      '#..#':'7',
      '#.#.':'|',
      '##..':'J'
      }

ts = {'|':2,'-':3,'F':5,'7':7,'L':11,'J':13}

def printer(g):
    for idy,line in enumerate(data):
        ll = ''
        for idx,_ in enumerate(line):
            ll += g[(idx,idy)]
        # board += '\n'
        print(ll)

def update():
    t = 0
    for i in graph:
        x,y = i
        c = ''
        cc = ''
        if graph[i] == '.':
            for dx,dy in drs:
                nx,ny = (x+dx,y+dy)
                if (nx,ny) not in graph: c += '#';cc += '#'
                if (nx,ny) in graph:cc += graph[(nx,ny)]
                if (nx,ny) in graph and dy == -1: 
                    if graph[(nx,ny)] in '-LJ#':c+='#'
                    else: c+='.'
                if (nx,ny) in graph and dx == 1:
                    if graph[(nx,ny)] in '|LF#':c+='#'
                    else: c+='.'
                if (nx,ny) in graph and dy == 1:
                    if graph[(nx,ny)] in '-F7#':c+='#'
                    else: c+='.'
                if (nx,ny) in graph and dx == -1:
                    if graph[(nx,ny)] in '|J7#':c+='#'
                    else: c+='.'
    #>v<^
            if cc[0] in '7J-' and cc[2] in 'FL-':
                graph[(x,y)] = '-' 
                t += (x+1+1000*(y+1))*ts['-']    
            if cc[1] in 'LJ|' and cc[3] in 'F7|':
                graph[(x,y)] = '|' 
                t += (x+1+1000*(y+1))*ts['|']
            if cc[2] in 'FL-' and cc[1] in 'LJ|':
                graph[(x,y)] = '7' 
                t += (x+1+1000*(y+1))*ts['7']
            if cc[0] in '7J-' and cc[1] in 'LJ|':
                graph[(x,y)] = 'F' 
                t += (x+1+1000*(y+1))*ts['F']
            if cc[3] in '|F7' and cc[0] in '-7J':
                graph[(x,y)] = 'L' 
                t += (x+1+1000*(y+1))*ts['L']
            if cc[3] in 'F7|' and cc[2] in 'FL-':
                graph[(x,y)] = 'J' 
                t += (x+1+1000*(y+1))*ts['J']
            if c in rp:
                graph[i] = rp[c]
                t += (x+1+1000*(y+1))*ts[rp[c]]    
    return t

p1 = 0
t = update()
cnt = 0
while t > 0:
    p1 += t
    t = update()

t = 0
for i in graph:
    x,y = i
    c = graph[i]
    if c in '-|FJL7': t += (1+y+(x)*1000)*ts[c]
# printer(graph)
print(t)

#part 2

gp2 = {i:graph[i] for i in graph}

pieces = {
    'F':((1,0),(0,1)),
    '-':((1,0),(-1,0)),
    'J':((0,-1),(-1,0)),
    '7':((0,1),(-1,0)),
    '|':((0,1),(0,-1)),
    'L':((0,-1),(1,0)),
    '#':((0,0)),'.':((0,0))
} 
drs = ((1,0),(0,1),(-1,0),(0,-1)) #rdlu >v<^

def can(c,r,g):
    res = ''
    adj = '' 
    for dc,dr in drs:
        nc,nr = (c+dc,r+dr)
        if (nc,nr) in g: adj += g[(nc,nr)]
        else: adj += '#'

    opt = ''
    if adj[0] in 'J7-': opt += 'y' 
    elif adj[0] in '.': opt += 'c'#r
    else: opt += 'n'
     
    if adj[1] in 'J|L': opt += 'y'#d
    elif adj[1] in '.': opt += 'c'#d
    else: opt += 'n'

    if adj[2] in 'FL-': opt += 'y'#l
    elif adj[2] in '.': opt += 'c'#l
    else: opt += 'n'

    if adj[3] in '|7F': opt += 'y'#u
    elif adj[3] in '.': opt += 'c'#u
    else: opt += 'n'
    #rdlu >v<^
    #forced moves:
    if opt.count('y') == 2:
        if opt[0] == 'y' and opt[1] == 'y':return 'F'   
        if opt[0] == 'y' and opt[2] == 'y':return '-'
        if opt[0] == 'y' and opt[3] == 'y':return 'L'
        if opt[1] == 'y' and opt[2] == 'y':return '7'
        if opt[1] == 'y' and opt[3] == 'y':return '|'
        if opt[2] == 'y' and opt[3] == 'y':return 'J'

    #unforced moves:     
    if opt[0] in 'yc' and opt[1] in 'yc' and opt[2] not in 'y' and opt[3] not in 'y': res += 'F'
    if opt[0] in 'yc' and opt[2] in 'yc' and opt[1] not in 'y' and opt[3] not in 'y': res += '-' 
    if opt[0] in 'yc' and opt[3] in 'yc' and opt[1] not in 'y' and opt[2] not in 'y': res += 'L'
    if opt[1] in 'yc' and opt[2] in 'yc' and opt[0] not in 'y' and opt[3] not in 'y': res += '7'
    if opt[1] in 'yc' and opt[3] in 'yc' and opt[0] not in 'y' and opt[2] not in 'y': res += '|'
    if opt[2] in 'yc' and opt[3] in 'yc' and opt[0] not in 'y' and opt[1] not in 'y': res += 'J'
    return res

def checkpath(c,r,g):
    queue= [(c,r)]
    for c,r in queue:
        p = g[(c,r)]
        for dc,dr in pieces[p]:
            nc,nr = c+dc,r+dr
            if (nc,nr) not in queue:
                queue.append((nc,nr))
                if g[(nc,nr)] == '.': return 0
    return 1

def update2(g):
    f = 0
    for c,r in g:
        if g[(c,r)] != '.':continue
        pos = can(c,r,g)
        if len(pos) == 1: 
            g[(c,r)] = pos
            f = 1 

        if len(pos) != 2: continue
        ok = 0
        for p in pos:
            if ok ==1:continue
            check = 0
            changed = [(c,r)]
            g[(c,r)] = p #update piece
            for dc,dr in pieces[p]:
                nc,nr = c+dc,r+dr
                if g[(nc,nr)] == '.':
                    npos = can(nc,nr,g)
                    if len(npos) == 1: #forced move
                        g[(nc,nr)] = npos
                        changed.append((nc,nr))
                        check = checkpath(nc,nr,g)
                        if check == 1:#if early termination
                            a,b = pos[0],pos[1]
                            if p == a: g[(c,r)] = b
                            else: g[(c,r)] = a
                            g[(nc,nr)] = '.'
                            ok = 1
                            break
            if check == 0:
                for i,j in changed: g[(i,j)] = '.'
    return f,g


f = 1
while f == 1:
    f,gp2 = update2(gp2)
# printer(gp2)

t = 0
for i in gp2:
    x,y = i
    c = gp2[i]
    if c in '-|FJL7': t += (1+y+(x)*1000)*ts[c]
print(t)
