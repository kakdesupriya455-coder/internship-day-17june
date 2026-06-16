# Write a program to count the number of positive, negative and zero numbers from a list of ten numbers entered by the user.

# positive = 0
# negative = 0
# zero = 0
# for i in range(10):
#     num = int(input("Enter ten numbers: "))
#     if num > 0:
#         positive += 1    
#     elif num < 0:
#         negative += 1   
#     else:

#         zero += 1
# print("Positive numbers:", positive)    
# print("Negative numbers:", negative)
# print("Zero numbers:", zero)


# skping the numbers which are divisible by 3
# for i in range(1,51):
#     if i % 3 == 0:
#         continue
#     print(i)

# find the first prime number
# for i in range(2, 100):
#     is_prime = True
#     for j in range(2, int(i**0.5) + 1):
#         if i % j == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print("The first prime number is:", i)
#         break

# student marks using list find the average marks of the students find the highest marks and lowest marks display scoring above the average marks
# marks = []
# for i in range(5):
#     mark = float(input("Enter the marks of student {}: ".format(i+1)))
#     marks.append(mark)
# average = sum(marks) / len(marks)
# highest = max(marks)
# lowest = min(marks)
# print("Average marks:", average)
# print("Highest marks:", highest)
# print("Lowest marks:", lowest)
# print("Students scoring above average:")

# dictionary-based student record : add a new key called "grade" , updete marks , display all keys and values
# students = {
#     "name": "supriya",
#     "roll_number": 35,
#     "marks": 88
# }
# students["grade"] = "A"
# students["marks"] = 90  
# print("Student Name:", students["name"])
# print("Roll Number:", students["roll_number"])
# print("Marks:", students["marks"])
# print("Grade:", students["grade"])

# pattern printing : Descending pattern of stars
for i in range( 7, 0, -1):
    for j in range(1, i - 1):
        print( end=" *")
    print()

# pattern printing : Ascending pattern of stars
for i in range(1, 6):
    for j in range(1, i + 1):
        print( end=" *")
    print()

# create menu-drive program using a while loop :add a number to a list, display the list, Exit
numbers = []

while True:
    print("\n Menu")
    print(" 1. Add a number")
    print(" 2. Display the list")
    print(" 3. Exit")

    choice = int (input("Enter your choice: "))
    if choice == 1:
       num = int(input("Enter your number"))
       numbers.append(num)
       print("successfuly added your number")
    elif choice == 2:
        print(" List",numbers)
    elif choice == 3:
        print("Exit..")
    else:
        print("Invalid your choice.")