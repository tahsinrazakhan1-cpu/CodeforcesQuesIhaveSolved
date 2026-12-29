n = int(input())
if n > 0 :
    print(n)
else :
    n = abs(n)
    lastdigit = n %10
    removed_last = n//10
    removed_seclast = (n//100)*10 + lastdigit
    print(max(-removed_last,-removed_seclast))

# In this question I need to find what the maximum value is if we remove the last digit and the second-last digit. If the maximum of the two of them, whichever is bigger, then we have to give it as an answer. 