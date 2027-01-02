num = input()
is_luckey = True
count = 0 
for i in num :
    if i == "4" or i == "7" :
        count += 1
 
for j in str(count) :
    if j == "4" or j == "7" :
        continue
    else :
        is_luckey = False
        break

if is_luckey :
    print("YES")
else :
    print("NO")