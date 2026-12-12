
# 1. Keyword Arguments (Named Parameters)
# Write a function student_info(name, age, course) and call it using keyword arguments.
# Goal: Understand calling functions with parameter names.

def student_info(name, age, course):
    print("Student Name:", name)
    print("Age:", age)
    print("Course:", course)

student_info(name="Alice", age=20, course="Mathematics")

# 2. Default + Keyword Arguments
# Write a function greet(name, message="Hello")
# Call it using:
# Only name
# Both name and message using keywords

def greet(name, message="Hello"):
    print(f"{message}, {name}!")

greet("Bob")
greet(name="Charlie", message="Hi")

# 3. Sum Using *args
# Write a function add_numbers(*args) that returns the sum of all numbers passed.
# Example:
# add_numbers(1, 2, 3, 4)

def add_numbers(*args):
      total = sum(args)
      print("The sum is:", total)
add_numbers(1, 2, 3, 4)


# 4. Find Maximum Using *args
# Write a function find_max(*numbers) that returns the largest number.

def find_max(*numbers):
    return max(numbers)

print("The maximum is:", find_max(1, 2, 3, 4))

# 5. Count Arguments Using *args
# Write a function count_args(*args) that returns how many arguments were passed.

def count_args(*args):
    return len(args)

print("The number of arguments is:", count_args(1, 2, 3, 4))

# 6. Display Student Details Using **kwargs
# Write a function display_details(**kwargs) that prints each key-value pair.
# Example:
# display_details(name="Alice", age=20, grade="A")

def display_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

display_details(name=["Alice", "Bob", "Charlie"], age=20, grade="A")


# 7. Check Key Exists Using **kwargs
# Write a function has_key(key, **kwargs) that returns True if key exists in kwargs.

def has_key(key, **kwargs):
    return key in kwargs
has_key("name", name="Alice", age=20, grade="A")  # Returns True
has_key("email", name="Alice", age=20, grade="A")  # Returns False

# 8. Mix Normal Args + *args
# Write a function multiply(factor, *numbers) that multiplies each number by factor
# and returns a list.

def multiply(factor, *numbers):
      return [factor * number for number in numbers]
multiply(2, 1, 2, 3)  # Returns [2, 4, 6]

# 9. Mix *args and **kwargs
# Write a function shopping_cart(*items, **prices) that:
# Prints all item names from items
# Prints price for each item found in prices

def shopping_cart(*items, **prices):
    print("Items in the cart:")
    for item in items:
        print(item)
    print("\nPrices:")
    for item in items:
        if item in prices:
            print(f"{item}: ${prices[item]}")
        else:
            print(f"{item}: Price not available")

shopping_cart("apple", "banana", "orange", apple=1.5, banana=0.75)


# 10. Keyword-Only Arguments
# Write a function create_user(username, *, is_admin=False)
# Call it:
# Once with default is_admin
# Once with is_admin=True
# Goal: Understand keyword-only arguments.

def create_user(username, *, is_admin=False):
    print(f"Username: {username}, Admin: {is_admin}")

create_user("user1")  # is_admin defaults to False
create_user("admin1", is_admin=True)  # is_admin set to True   


