
arr = [1,2,3,4,5]
print(arr)

count = 0
for i in arr:
   count += 1
print(count)

print(arr[-1])

arr.append(6)
print(arr)

arr.insert(2,1)
print(arr)

arr.remove(2)
print(arr)

arr.pop(3)
print(arr)

# Find the frequency of each element in a list and store it in a dictionary.

dict_1 = {}
for i in arr:
   sum = 0
   if i not in dict_1:
      dict_1[i] = sum + 1
   else:
      dict_1[i] += 1
print(dict_1)

# Reverse a list.

new = []
for i in arr:
   new.insert(0,i)
print(new)

# Find the maximum and minimum values in a list.

arr_2 = [11,22,33,44,55]
max_num = arr_2[0]
min_num = arr_2[0]
for i in arr_2:
   if max_num < i:
      max_num = i
   else:
      min_num = i

print(min_num,max_num)

# Concatenate two lists.

list_1 = [1,2,3,4,5]
list_2 = [6,7,8,9,10]

for i in list_2:
   list_1.append(i)

print(list_1)

#   Create a list of even numbers between 1 and 50 using list comprehension.

even = [i for i in range(1, 51) if i % 2 == 0]
print(even)


# Rotate a list to the right by k positions.

list_3 = [1,2,3,4,5]
k = 2
k = k % len(list_3)
rotated_list = list_3[-k:] + list_3[:-k]
print(rotated_list)

# Check if a list is a palindrome.

rev = [1,2,2,3,2,1]
new = []
for i in rev:
   new.insert(0,i)
if new == rev:
   print("Palindrome")
else:
   print("Not Palindrome")


