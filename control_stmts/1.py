# 01. Break Statement
# Write a program that prints numbers from 1 to 10 but stops when the number is 6.

i = 0
while i < 10:
   if i == 6:
      break
   i += 1
   print(i)

# 02. Continue Statement
# Write a program to print numbers from 1 to 10, but skip printing 5.

i = 0
while i < 10:
   i += 1
   if i == 5:
      continue
   print(i)

# 03. Break in a Loop
# Ask the user to enter numbers repeatedly. Stop the loop when the user enters 0.

while True:
   user_input = int(input("Enter a number: "))
   if user_input == 0:
      break

# 04. Continue with Even Numbers
# Print numbers from 1 to 20, but skip all even numbers using continue.

i = 0
while i < 20:
   i += 1
   if i % 2 == 0:
      continue
   print(i)

# 05. Pass Statement (Placeholder)
# Write a program that checks a number.
# If the number is positive, do nothing using pass.
# If the number is negative, print "Negative number".

user_input = int(input("Enter a number: "))

while True:
   if user_input > 0:
      pass
   else:
      print("You entered a negative number or zero.")
      break

# 06. Break with Search
# Given a list of numbers, search for a specific number.
# When found, print "Found" and exit the loop using break.

arr = [1, 2, 3, 4, 5]
search = 3

for i in arr:
   if i == search:
      print("Found the search value.")
      break

# 07. Continue in a String
# Print all characters of a string except vowels using continue.

sentence = "This is a sample sentence."
vowels = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']

for char in sentence:
   if char in vowels:
      continue
   print(char, end="")

# 08.Break in Nested Loop
# Print numbers from 1 to 5.
# Stop completely when the number reaches 3.

for i in range(1, 6):
   for j in range(1, 6):
      print(f"i: {i}, j: {j}")
      if j == 3:
         break
   if i == 3:
      break

# 09. Pass in Loop
# Loop through numbers from 1 to 5.
# Use pass when the number is 3, and print all numbers.

for i in range(1, 6):
   if i == 3:
      pass
   print(i)

# 10. Break vs Continue
# Print numbers from 1 to 10:
# Use continue when the number is divisible by 3
# Use break when the number becomes greater than 8


for i in range(1,11):
   if i % 3 == 0:
      continue
   elif i > 8:
      break
   print(i)