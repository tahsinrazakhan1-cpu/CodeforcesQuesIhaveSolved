# "First, calculate the total cost of all the bananas. Then subtract the money the soldier already has to find how much he needs to borrow."
k,n,w = map(int,input().split())
total_price = 0
for i in range(1,w+1):
    total_price += i*k
moneyb = total_price -n
if moneyb < 0 :
    print(0)
else :
    print(moneyb)