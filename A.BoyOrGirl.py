# The plan is to use a set to solve this problem.
# The order of elements does not matter here.
# According to the question, if the number of unique characters is odd,
# the person is male; otherwise, the person is female.
name = input()
unique = set(name)
if len(unique)%2 == 0 :
    print("CHAT WITH HER!")
else :
    print("IGNORE HIM!")