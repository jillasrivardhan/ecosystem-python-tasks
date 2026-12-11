
# Write a Python function that takes two positional arguments and prints their sum.

def add (a, b):
    print("The sum is:", a + b)
add(5, 10)

# Write a function using positional arguments to display a person’s first name and last name.

def name (first_name, last_name):
    print("First Name:", first_name)
    print("Last Name:", last_name)

name("John", "Doe")

# Create a function that accepts length and width as positional arguments and prints the area of a rectangle.

def rectangle_area(length, width):
    print("The area of the rectangle is:", length * width)

rectangle_area(5, 10)

# Write a function that takes two positional arguments and prints their product.

def product(a, b):
    print("The product is:", a * b)

product(5, 10)

# Create a function that accepts a number as a positional argument and prints its square.

def square(number):
    print("The square is:", number ** 2)

square(5)

# Write a Python function with one default argument that prints a greeting message.

def greeting(name="Guest"):
    print("Hello, ", name , "!")

greeting()
greeting("mani")

# Create a function where the default value of the argument is "Guest" and print the name.
def print_name(name="dominic toretto"):
    print("The name is:", name)

print_name()
print_name("brian o'conner")

# Write a function that takes two arguments, where the second argument has a default value.

def two_args(a, b="Default"):
    print("Argument 1:", a)
    print("Argument 2:", b)

two_args("mia")

# Create a function to calculate the total price where tax is a default argument.

def total_price(price, tax=0.1):
    total = price + (price * tax)
    print("The total price is:", total)

total_price(100)

# Write a function that takes a name and a default grade and prints both.

def student_info(name, grade="A"):
    print("Student Name:", name)
    print("Grade:", grade)

student_info("paul")
student_info("walker", "B")