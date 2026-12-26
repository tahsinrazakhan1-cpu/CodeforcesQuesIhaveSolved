# it has simple logic just i have to substract 1 if last digit is not zero and dilite the last digit if its zero 

n, k = map(int,input().split())

while k > 0 :
    k-= 1
    Ldigit = n%10 
    if Ldigit == 0 :
        n //= 10 
    else :
        n -= 1 

    
print(n)