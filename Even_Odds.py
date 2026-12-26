# This method is not good because it takes too much time because I am making a complete list that is not required. I need to find just the position of the even or odd I need. 
# m-1 failed 
# The logic is simple. First, I need to add all the odd numbers to a list,
# followed by the even numbers.
# Then, I need to find the element at the (k + 1)th position.
# The list should contain all numbers from 1 to n.
# n,k = map(int , input().split())
# in the first test case 10 3 the list will be like 1 3 5 7 9 2 4 6 8 10 
# at the thred position there is 5 there 

# OdEvlist = []

# for i in range(1,n+1):
#     if i%2 != 0 :
#         OdEvlist.append(i)
        
# for i in range(1,n+1):
#     if i%2 == 0 :
#         OdEvlist.append(i)

# print(OdEvlist[k-1])

# method - 2 
# Now, instead of creating the entire list, I'll directly calculate which odd or even number is at the given position.

# First, I'll calculate how many odd numbers exist from 1 to n.
# Then, I'll check whether k falls within the odd-number section or the even-number section.
# If k is less than or equal to the number of odd numbers, I'll find the kth odd number.
# Otherwise, I'll subtract the number of odd numbers from k.
# This gives me the position of the required even number.
# Finally, I'll calculate that number directly without creating a list.

n,k = map(int , input().split())

odd_count = (n + 1)// 2  #to find the divition of becux n is odd number is one more then the even 

if k <= odd_count :
    print(2*k -1) #this used to find the odd number 
else :
    print(2*(k - odd_count))

