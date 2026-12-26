"""
Take the minimum number of coins whose sum is strictly larger than the
remaining coins' sum (so the twin cannot claim an equal/bigger pile).

Plan: sort ascending. Your coins are the largest ones, the twin keeps the
smallest ones. Greedily move coins from the twin's side to yours (always the
biggest remaining coin) until your sum > twin's sum. That greedy choice gives
the minimum count.
"""
n = int(input())
nCoins = sorted(map(int , input().split()))

my_sum = 0 
twin_sum = sum(nCoins) 
taken = 0 

for value in reversed(nCoins):
    if my_sum > twin_sum :
        break
    my_sum += value
    twin_sum -= value
    taken += 1 
    
print(taken)
