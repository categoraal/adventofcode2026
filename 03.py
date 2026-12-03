data = open('in3').read().strip().split('\n')
Y = len(data)
X = len(data[0])
a=b=0
for y in range(Y-1):
    for x in range(X-1):
        dis = min(X-x,Y-y)
        for d in range(1,dis):
            if data[y][x] == '#' and data[y+d][x] == '#' and data[y][x+d] == '#' and data[y+d][x+d] == '#': a += 1
            if d > 1:
                for d2 in range(1,d):    
                    if data[y][x+d2] == '#' and data[y+d2][x+d]== '#' and data[y+d-d2][x]== '#' and  data[y+d][x+d-d2]== '#':b+=1

print(a)
print(a+b)