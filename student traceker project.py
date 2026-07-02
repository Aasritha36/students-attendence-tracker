strength=int(input("Enter total no.of students in that class"))
students=[]
print("=== ATTENDANCE MANAGEMENT SYSTEM ===")
print("1 -- Add Present Student Name")
print("2 -- View Live Attendance Report")
print("3 -- Exit") 
while True:
    x=int(input("--enter choice b/w(1-3)--:"))
    if x==1:
        n=input("Enter student name")
        students.append(n)
    elif x==2:
        print(f"current list of name:{students}")
        print(f"total present students are:{len(students)}")
    elif x==3:
        print("Exit")
        break
    else:
        print("invalid choice please try again")
print(students)
print("total present students are:",len(students))
print("total absentees are:",strength-len(students))