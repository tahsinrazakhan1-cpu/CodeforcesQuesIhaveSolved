# que 1 
t = int(input())
for _ in range(t):
    n = int(input())
    sq = list(map(int,input().split()))
    sq_copy = [] 
    count = 0
    
    for k in range(n-1 , -1 ,-1):
        for i in range(k):
            for j in range(k):
                if (sq[i] not in sq_copy and sq[j] not in sq_copy and sq[i]+sq[j]== sq[k]):
                    sq_copy.append(sq[k])
                    count+= 1
                    break 
            if sq[k] in sq_copy :
                break

    print(count)

#ques 2                       
t =int(input())
for _ in range(t):
    n,m = map(int,input().split())
    x,y = map(int,input().split())
    if x == 1 or x == n or y == 1 or y == m or (n*m)%2 == 0 :
        print("Alice")
    else :
        print("Bob")

# que 3

t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    groups = [a]
    ans = 0

    for bit in range(19, -1, -1):
        new_groups = []

        for group in groups:
            zero = []
            one = []

            for x in group:
                if (x >> bit) & 1:
                    one.append(x)
                else:
                    zero.append(x)

            if len(zero) >= k:
                new_groups.append(zero)

            if len(one) >= k:
                new_groups.append(one)

        if new_groups:
            groups = new_groups
        else:
            ans |= (1 << bit)

    print(ans)