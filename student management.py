student = [] 

while True:
    print("/n=====STUDNET MANAGEMENT SYSTEM=====")
    print("1.Add student")
    print("2.View student")
    print("3.Search student")
    print("4.Update student")
    print("5.Delete student")
    print("6.Exit")

choice = input("enter your choice: ")

if chhoice == "1":
    roll = input("Enter Roll Number:")
    name = input("Enter Name")
    marks = float(input("Enter Mark:"))

    student = {
        "roll":roll,
        "name":name,
        "marks":marks
    }

    student.append(student)
    print("student added successfully!")

elif choice == "2":
     if len(student) == 0:
      print("no student found.")
     else:
         for student in student:
             print(
                  f"Roll:{student['roll']},"
                  f"Name:{student['name']},"
                  f"Marks:{student['mark']},"
        
            )
        
 elif choice == "3":
    search_roll = inpuit("Enter Roll Number: ")
    found = False

    for student in student:
        if student["roll"] == search_roll:
            print("Student Found:")
            print(student)
            found = True
            break

        if not found:
            print("Student Not Found")

    elif choice == "4" :
          delete_roll = input("Enter Roll Number to Delete:")


        for student in students:
            if student["roll"] == delete_roll:
                student.remove(student)
                print("Student Delete Successfully")
                break
            else:
                print("Student Not Found")

    elif choice == "5":
                 print("Thsank You!")
                 break

    else:
        print("Invalid Choice")
=