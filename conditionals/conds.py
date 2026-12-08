num = 5
num_2 = 10
num_3 = 15

if num > 0:
   print("The number is positive.")
elif num == 0:
   print("The number is zero.")
else:
   print("The number is negative.")

if num % 2 == 0:
   print("The number is even.")
else:
   print("The number is odd.")

age = 18

if age >= 18:
   print("You are an adult.")
else:
   print("You are a minor.")

if num > num_2:
   print("num is greater than num_2.")
else:
   print("num is less than num_2.")

if num_3 > num_2 and num_3 > num:
   print("num_3 is the largest number.")
elif num_2 > num and num_2 > num_3:
   print("num_2 is the largest number.")
else:
   print("num is the largest number.")

year = 2024

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
   print(f"{year} is a leap year.") 
else:
   print(f"{year} is not a leap year.")

letter = 'A'

if letter in ['A', 'E', 'I', 'O', 'U', 'a', 'e', 'i', 'o', 'u']:
   print(f"{letter} is a vowel.")
else:
   print(f"{letter} is a consonant.")

if letter > chr(64) and letter < chr(91) and letter > chr(96) and letter < chr(123):
   print(f"{letter} is an alphabet.")
elif letter >= 0 and letter <= 999:
   print(f"{letter} is a number.")
else:
   print(f"{letter} is a special character.")