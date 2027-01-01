# Here I just need to ignore wub and add the real string there.
st = input()

result = ""
i = 0 
while i < len(st):
    if i+2 < len(st) and (st[i] == "W") and (st[i+1] == "U")  and (st[i+2] == "B") :
        result += " "
        i+=3 
    else :
        result += st[i]
        i+=1



result = " ".join(result.split())

print(result)