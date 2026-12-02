pro = open('in2').read().strip()
path = 'roygbv'
p = 'r' 
a = 0
for ins in pro:
    f = 0 
    steps = 0
    for np in path+path:
        if np == p and f == 0:
            f = 1
        elif np != ins and f == 1:
            steps += 1
        elif np == ins and f == 1:
            steps += 1
            a += steps
            p = ins
            break
print(a)
print(6*len(pro)-5)
   