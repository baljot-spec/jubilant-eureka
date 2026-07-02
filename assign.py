
import keyword

print("Python Keywords:")
print(keyword.kwlist)


x = 10
print("Value:", x)
print("Type:", type(x))

numbers = (10, 20, 30, 40)

print("Last Element:", numbers[-1])
print("Second Element:", numbers[1])


num = int("123")
result = num + 10

print("Result:", result)

num = 45.89
integer_num = int(num)

print("Float:", num)
print("Integer:", integer_num)

str1 = "Hello"
str2 = "World"

new_string = str1 + " " + str2

print("Joined String:", new_string)
print("Length:", len(new_string))

flag = True

print("Value:", flag)
print("Type:", type(flag))


t = (10, 20, 30, 40, 50)

print("Length of Tuple:", len(t))

language = "Python"
version = 3.13

result = language + str(version)

print(result)


student_name = input("Enter Student Name: ")
age = int(input("Enter Age: "))
city = input("Enter City: ")
course = input("Enter Course Name: ")

marks1 = float(input("Enter Marks in Subject 1: "))
marks2 = float(input("Enter Marks in Subject 2: "))
marks3 = float(input("Enter Marks in Subject 3: "))

total = marks1 + marks2 + marks3
percentage = total / 3

print("\n----- Student Details -----")
print("Name:", student_name)
print("Age:", age)
print("City:", city)
print("Course:", course)
print("Percentage:", percentage)


subjects = ["Python", "SQL", "Excel", "Tableau"]

# a. Display complete list
print("Complete List:", subjects)

# b. Display first and last subject
print("First Subject:", subjects[0])
print("Last Subject:", subjects[-1])

# c. Add one new subject between Python and SQL
subjects.insert(1, "Java")
print("After Inserting Java:", subjects)

# d. Delete Excel
subjects.remove("Excel")
print("After Removing Excel:", subjects)

# e. Copy the list
new_subjects = subjects.copy()
print("Copied List:", new_subjects)

# f. Sort the new list
new_subjects.sort()
print("Sorted List:", new_subjects)

# g. Check if Excel is present
print("Is Excel Present?", "Excel" in subjects)
[11:44 am, 2/7/2026] Ramu 🐍: # 12. Boolean Operators

attendance = True
assignment_submitted = False

# a. Operator to get True
print("attendance or assignment_submitted =", attendance or assignment_submitted)

# b. Operator to get False
print("attendance and assignment_submitted =", attendance and assignment_submitted)

# c. Operator to make attendance False
print("not attendance =", not attendance)