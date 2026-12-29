stri = input().lower()
result = ""
vowel = "aeiouy"
for i in stri:
    if i not in vowel :
        result += "." + i
    
print(result)

