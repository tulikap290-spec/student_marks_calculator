
print("STUDENT MARKS CALCULATOR")

name = input("Enter Student Name: ")

math = int(input("Enter Math Marks: "))
science = int(input("Enter Science Marks: "))
english = int(input("Enter English Marks: "))
history = int(input("Enter History Marks: "))
geography = int(input("Enter Geography Marks: "))

total = math + science + english + history + geography

percentage = total / 5

print("\n----- STUDENT RESULT -----")
print("Name:", name)
print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")

if percentage >= 40:
    print("Result: PASS")
