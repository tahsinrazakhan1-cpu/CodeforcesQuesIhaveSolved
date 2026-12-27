#  in this ques we wants to find the "length" of the maximum non decreasing sequence 
# for that i will check for the 
# 1.from where the sequces start 
# 2.which length it continue 
# 3.if something smalller comes store it in max length move to the next sequce where if it is greater then the last one then i will update it with new one 
# sounds like a plain  
n = int(input())
sq = list(map(int,input().split()))
max_len = 1
n_len = 1
for i in range(1,len(sq)):
    
    if sq[i] >= sq[i-1]:
        n_len += 1 
    else :
      n_len = 1  
      
    if n_len > max_len:
        max_len = n_len

print(max_len)     