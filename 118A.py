# wrong

# # In my mind I think I need to use a list for solving this question. 

# stri = input()
# lstri = stri.lower()
# vowel = "aeiou"
# result = []
# rresult = ""
# for i in lstri :
#     if i  in vowel :
#         result.insert(len(result)-1,".")
#     else :
#         result.append(i)

# for k in result:
#     rresult += k

# print(rresult)


# retry

stri = input().lower()
result = ""
vowel = "aeiouy"
for i in stri:
    if i not in vowel :
        result += "." + i
    
print(result)

