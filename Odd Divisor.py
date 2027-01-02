t = int(input())
for _ in range(t):
    n = int(input())
    is_exist = True

    if (n & (n-1)) == 0:
        print("NO")
        is_exist = False

    if is_exist:
        print("YES")