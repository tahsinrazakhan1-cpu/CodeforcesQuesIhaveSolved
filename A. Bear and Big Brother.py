# in the first year 
# l will be 12 and b will be 14 
# in the second year a will be 36 and 28 the lamak is strikly greater then the b therefore the condition is fullfilled 

a,b = map(int,input().split())
Nyear = 0 
while True :
    Nyear += 1 
    a *= 3 
    b *= 2 
    if a > b :
        break 
print(Nyear)
