
# i = 1 
# while i <= 10:
#    print(i)
#    i+=1

# i = 10
# while i >= 1:
#    print(i)
#    i -= 1


# while i <= 20:
#    if i % 2 == 0:
#       print(i)
#    i += 1

i = 0 
while i <= 20:
   if i % 2 != 0:
      print(i)
   i += 1

sum = 0
i = 0
while i <= 20:
   sum += i
   i += 1
print(sum)

num = 5
i = 1
while i <= 10:
   print(num , "X", i , "=",num * i)
   i += 1 

number = 1234
count = 0
while number > 0:
    number = number // 10
    count += 1
print(count) 

num = 1234
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reversed number:", reverse)

num = 1

while num <= 100:
    if num % 5 == 0:
        print(num, end=" ")
    num += 1

num = 5
factorial = 1
i = 1

while i <= num:
    factorial = factorial * i
    i += 1

print("Factorial:", factorial)