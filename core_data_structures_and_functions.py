# ==========================================
# Core Data Structures Programs
# ==========================================


# 1. LIST PROGRAM
print("----- LIST PROGRAM -----")

# Creating a list
fruits = ["apple", "mango", "banana", "orange"]

print("Original List:", fruits)

# Adding item
fruits.append("grape")

print("After adding grape:", fruits)

# Removing item
fruits.remove("banana")

print("After removing banana:", fruits)


# ==========================================


# 2. TUPLE PROGRAM
print("\n----- TUPLE PROGRAM -----")

# Creating a tuple
student_details = ("Nihala", 18, "Python")

print("Student Details:", student_details)

print("Student Name:", student_details[0])
print("Age:", student_details[1])
print("Course:", student_details[2])


# ==========================================


# 3. SET PROGRAM
print("\n----- SET PROGRAM -----")

# Creating set with duplicate values
numbers = {1, 2, 3, 3, 4, 5, 5}

print("Set after removing duplicates:", numbers)

# Adding value
numbers.add(6)

print("After adding 6:", numbers)


# ==========================================


# 4. DICTIONARY PROGRAM
print("\n----- DICTIONARY PROGRAM -----")

# Creating dictionary
student = {
    "name": "Nihala",
    "age": 18,
    "course": "Python",
    "city": "Palakkad"
}


print("Student Information:")
print(student)

print("Student Name:", student["name"])
print("Course:", student["course"])


# ==========================================
# Function Based Programs
# ==========================================


# 1. Addition Function

print("\n----- FUNCTION PROGRAMS -----")


def add_numbers(a, b):
    return a + b


result = add_numbers(10, 20)

print("Addition Result:", result)



# ==========================================


# 2. Calculator Function


def calculator(a, b, operation):

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        return a / b

    else:
        return "Invalid Operation"



print("Addition:", calculator(20, 10, "add"))

print("Subtraction:", calculator(20, 10, "subtract"))

print("Multiplication:", calculator(20, 10, "multiply"))

print("Division:", calculator(20, 10, "divide"))



# ==========================================


# 3. Find Largest Number Function


def find_largest(numbers):

    largest = numbers[0]

    for num in numbers:

        if num > largest:
            largest = num

    return largest



number_list = [10, 50, 30, 90, 40]

print("Largest Number:", find_largest(number_list))



# ==========================================


# 4. Even or Odd Function


def check_even_odd(number):

    if number % 2 == 0:
        return "Even"

    else:
        return "Odd"



print("Number 8 is:", check_even_odd(8))

print("Number 7 is:", check_even_odd(7))


# ==========================================

print("\nAll Programs Executed Successfully!")

