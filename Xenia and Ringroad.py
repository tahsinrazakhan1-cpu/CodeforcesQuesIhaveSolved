# theb time limit is only about two sec i nned to do with the maths 
# the clock wise rotation requres the maths
# Next house > Current house: Subtract directly.
# Next house < Current house: Move clockwise around the ring.
# Next house = Current house: Add 0.
# this is the goal  


n,m = map(int,input().split())
tsk =  list(map(int,input().split()))
tsk.insert(0,1)
n_days = 0 

for i in range(1,len(tsk)):
    if tsk[i] > tsk[i-1] :
        n_days += (tsk[i] - tsk[i-1]) 
    elif tsk[i] < tsk[i-1] :
        n_days += n - (tsk[i-1] - tsk[i])
    else :
        n_days += 0

print(n_days)