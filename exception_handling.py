# # Student Management System
# import json s
# class Duplicatestudenterror(Exception):
#     pass
# class studentnotfounderror(Exception):
#     pass
# class Invalidageerror(Exception):
#     pass

# def save_students(students):
#     try:
#         with open("students.txt", "w") as file:
#             json.dump(students, file, indent = 4)

#         print("Student data save succesfully.")
    
#     except OSError as e:
#         print("Error while saving file:", e)

# def read_students():
#     try:
#         with open("students.txt", "r") as file:
#             students = json.load(file)
#             return students
    
#     except FileNotFoundError:
#         print("File not found. Creating new records.")
#         return{}

#     except OSError as e:
#         print("Error while reading file:", e)
#         return None

#     except json.JSONDecodeError:
#         print("File is empty or contain invalid data.")
#         return None

# students = read_students()

# if students is None:
#     print("Unable to load student records.")
#     exit()

# students = {
#     int(student_id): details
#     for student_id, details in students.items()
#     }

# student_ids = set(students.keys())

# total_marks = sum(
#     details["marks"]
#     for details in students.values()
#     )

# while True:
#     print("===== STUDENT MANAGEMENT SYSTEM =====")
#     print("1. Add student")
#     print("2. View all students")
#     print("3. Search student")
#     print("4. Calculate Average Marks")
#     print("5. Exit")
   
#     try:
#         choice = int(input("Enter your choice: "))
        
#         if choice == 1:
#             print("Add student")
            
#             while True:
#                 try: 
#                     student_id = int(input("Enter Student ID: "))
                    
#                     if student_id in student_ids:
#                         raise Duplicatestudenterror("student ID already exist!")
#                     print("Student ID accepted.")
                    
#                     break
#                 except ValueError:
#                     print("Invalid input! Student ID must be a number.")
                
#                 except Duplicatestudenterror as e:
#                     print(e)
#                     print("Please enter a different student ID.")
            
#             while True:
#                 try:
#                     age = int(input("Enter student age: "))
                    
#                     if 17 <= age <= 30:
#                         print("Valid age.")
#                         break
#                     else:
#                         raise Invalidageerror("age must be between 17 and 30")
                
#                 except ValueError:
#                     print("Invalid input! Age must be a number between 17 and 30.")

#                 except Invalidageerror as e:
#                     print(e)
#                     print("Please enter values between 17 and 30")
#             while True:
#                 try: 
#                     marks = int(input("Enter the marks: "))
                    
#                     if 0 <= marks <= 100:
#                         print("Valid marks.")
#                         break
#                     else:
#                         print("Invalid input! marks must be between 0 to 100.")
                
#                 except ValueError:
#                     print("Invalid input! marks must be between 0 to 100")

#             students[student_id] = {
#                 "age": age,
#                 "marks": marks
#                 }
#             student_ids.add(student_id)
#             total_marks += marks

#             save_students(students)
#             print("student added succesfully!")           
        
#         elif choice == 2:
        
#             print("======= ALL STUDENTS ======")

#             if not students:
#                 print("No students available.")

#             else:
#                 for student_id, details in students.items():
#                     print("Student ID:", student_id)
#                     print("Age:", details["age"])
#                     print("Marks:", details["marks"])
#                     print("----------------")

        
#         elif choice == 3:
#             print("Search student")
            
#             if not student_ids:
#                 print("no students available! please add a student first.")
#                 continue
            
#             while True:
#                 try:
#                     student_id = int(input("enter student ID to search: "))
                    
#                     if student_id not in student_ids:
#                         raise studentnotfounderror("student ID not found!")
#                     print("student found successfully!")
#                     print("student ID:", student_id)
#                     print("age:", students[student_id]["age"])
#                     print("Marks:", students[student_id]["marks"])
#                     break
                
#                 except ValueError:
#                     print("Invalid input! student ID must be a number.")
                
#                 except studentnotfounderror as e:
#                     print(e)
#                     print("Please enter an existing student ID.")
       
#         elif choice == 4:
#             print("Calculate average marks")
#             try:
#                     number_of_students = len(student_ids)
#                     average = total_marks / number_of_students
#                     print("average marks:", average)

#             except ZeroDivisionError:
#                     print("cannot calculate average.")
#                     print("No students are registered.")

#         elif choice == 5:
#             save_students(students)
#             print("Exiting...")
#             break
#         else:
#             print("Invalid choice!")
    
#     except ValueError:
#         print("invalid input! Please enter a number between 1 and 5")

while True:
    try:
        a = input("Enter the value between 5 and 9: ")
        if a == "quit":
            print("valid input.")
            break

        a = int(a)
        if (a < 5 or a > 9):
            raise ValueError("value should be between 5 and 9")
        print("valid input", a)
        break
    except ValueError as e: 
        print("Error: ",e)
        

    
