# Function in Python

def display():
    print("Welcome to Python")

def employee():
    print("Temp Student")

def studentInfo(rollno, stname, rank):
    print("Roll No :", rollno)
    print("Name    :", stname)
    print("Rank    :", rank)

def employeeData(empid, empname, salary):
    print("Employee ID   :", empid)
    print("Employee Name :", empname)
    print("Salary        :", salary)

def data(*x):
    print(x)

def college_info(clg_name="NGP", Department="CSE"):
    print("College    :", clg_name)
    print("Department :", Department)

def add():
    return 10 + 20

def calc():
    no1 = int(input("Enter first number: "))
    no2 = int(input("Enter second number: "))
    return no1 + no2

def bookInfo():
    return "B-1", "Complete Reference of Python", 1500.00


# Function Calls
display()
employee()

studentInfo(101, "Arun", 1)

employeeData("EMP-1", "ABC", 30000.00)

data(1, 2, 3)
data(30, 40, 50, 60)

college_info()

print("Addition =", add())
print("Sum =", calc())

bookid, bookname, price = bookInfo()
print("Book ID   :", bookid)
print("Book Name :", bookname)
print("Price     :", price)