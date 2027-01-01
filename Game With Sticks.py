# Agar n ya m me se jo bhi minimum hai...uski value agar odd hai tabhi akshat jeetega else Malvika will win
n,m = map(int,input().split())
if min(n,m)%2 == 0 :
    print("Malvika")
else :
    print("Akshat")