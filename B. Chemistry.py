# Goal:
# Count how many unique characters appear an even or odd number of times.
#
# A string can be rearranged into a palindrome if:
# 1. All characters have even frequencies (odd = 0).
# 2. Only one character has an odd frequency (odd = 1).
#
# We must remove exactly k characters.
# We don't need to actually remove them.
# We only need to check whether a palindrome is possible.
#
# Condition: odd <= k + 1
#
# Why?
# We can remove characters to reduce the number of odd frequencies.
# We can leave at most one odd-frequency character.
# If odd > k + 1, we cannot remove enough characters.
# If odd <= k + 1, a palindrome is possible after k removals.

t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    s = input()

    even = 0
    odd = 0
    uniq = []

    # Find all unique characters
    for i in s:
        if i not in uniq:
            uniq.append(i)

    # Count even and odd frequencies
    for ch in uniq:
        count = s.count(ch)

        if count % 2 == 0:
            even += 1
        else:
            odd += 1

    # Check whether exactly k removals can leave a palindrome
    if odd <= k + 1:
        print("yes")
    else:
        print("no")
