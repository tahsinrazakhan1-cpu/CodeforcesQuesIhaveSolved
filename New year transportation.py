n,t = map(int,input().split())
jup = list(map(int,input().split()))
posi = 1
reched = False 
while posi < n :
    posi = posi + jup[posi-1]
    if posi == t :
        reched = True
        print("YES")
        break

if not reched:
    print("NO")


# This question was relatively easy. We just need to find if it can reach the position number t in the given sequence or be able to. I just need to add the jump position - 1 to the positions. If the position gets equal to t, then say yes, or otherwise say no. 