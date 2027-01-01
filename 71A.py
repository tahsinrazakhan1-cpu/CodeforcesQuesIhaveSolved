# I just need to take the first word and the last word from the string and add it with the `len - 2`. \
n = int(input())
for _ in range(n):
    st = input()
    if len(st) > 10 :
        result = f"{st[0]}{len(st)-2}{st[-1]}"
    else :
        result = st
    print(result)