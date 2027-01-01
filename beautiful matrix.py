# In this question I need to find where the one is located and how far it is from the middle position. 
mat = []
for _ in range(5):
    mat.append(list(map(int,input().split())))
posi_i = 0 # I dont think it s requred 
posi_j = 0
for i in range(5):
    for j in range(5):
        if mat[i][j] == 1 :
            posi_i = i 
            posi_j = j 
moves = abs(posi_i - 2) + abs(posi_j - 2)
print(moves)
