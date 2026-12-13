
# Print a string entered by the user.

user_input = input("Enter a string: ")
print(user_input)

# Find the length of a string.

count = 0
for i in user_input:
   count += 1
print(count)

# Count number of vowels in a string.

vowels = ['a','e','i','o','u','A','E','I','O','U']
total = 0
for i in user_input:
   if i in vowels:
      total += 1
print(total)

# Count number of consonants in a string.

vowels = ['a','e','i','o','u','A','E','I','O','U']
total = 0
for i in user_input:
   if i not in vowels:
      total += 1
print(total)

# Reverse a string.

for i in range(len(user_input)-1, -1, -1):
   print(user_input[i], end="")
print()

# Check whether a string is a palindrome.

new_str = ""
for i in range(len(user_input)-1, -1, -1):
   new_str += user_input[i]
if new_str == user_input:
   print("The string is a palindrome.")
else:
   print("The string is not a palindrome.")

# Convert string to uppercase.

s = "hello world"
result = ""

for ch in s:
    if 'a' <= ch <= 'z':
        result += chr(ord(ch) - 32)
    else:
        result += ch

print(result)

# Convert string to lowercase.

s = "HELLO WorLD"
result = ""

for ch in s:
    if 'A' <= ch <= 'Z':
        result += chr(ord(ch) + 32)
    else:
        result += ch

print(result)

# Count number of words in a sentence.

words = user_input.split()
count = 0
for i in words:
   count += 1
print(count)

# Remove spaces from a string.

words = user_input.split()
new_str = ""
for i in words:
   count = 0
   if i == " ":
      count += 1
   else:
      new_str += i
print(new_str,count)

# Replace one character with another.
import random
new_char = ""
strings = "manasa"

for i in strings:
   new_char += chr(random.randint(0,255))
print(new_char)

# Find first occurrence of a character.
# Find last occurrence of a character.
# Count digits in a string.
# Count special characters in a string.
# Toggle case of each letter in a string.
