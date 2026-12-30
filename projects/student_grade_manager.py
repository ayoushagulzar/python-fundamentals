import time

students = {}

# ================================= ADD STUDENT FUNCTION =================================
def add_student():

    while True:
        student_id = input("Enter student ID(e.g. K01): ").upper()
        if not student_id.isalnum():
            print("Please enter a valid ID.\n")
        elif student_id in students:
            print("ID already exists.\n")     
        else:
            break 

    while True:
        student_name = input("Enter student name: ").title()
        if not student_name.replace(" ", "").isalpha():
            print("Please enter a valid name.\n")     
        else:
            break 

    while True:
        phone = input ("Enter phone no (11 digits only , without space or hyphen): ")
        if not phone.isdigit() or len(phone)!=11:
            print("Please enter a valid phone number.\n")
        elif any(student["Phone"] == phone for student in students.values()):
            print("Phone no: already exists.\n")    
        else:
            break   

    while True:
        email = input ("Enter your university email address (e.g. abc@nu.edu.pk): ")
        if not email.endswith("@nu.edu.pk") or email.startswith("@"):
            print("Please enter a valid email.\n")
        elif any(student["Email"] == email for student in students.values()):
            print("Email already exists.\n")     
        else:
            break  
                

    students[student_id] ={ 
            "Name"   : student_name,
            "Phone"  : phone,
            "Email"  : email,
            "Marks"  : {}
            }
        
    print("Student added successfully!\n")                  
 
# ================================= ADD MARKS FUNCTION ===================================
def add_marks():

    student_id = input("Enter student ID to add their marks: ").upper()
    if student_id not in students:
        print("Student ID not found!")
        return

    print(f"\nStudent ID: {student_id}") 
    
    for subject in ("OOP", "DLD", "MVC", "CCE", "PST"): 
        while True:       
            try:
                marks = float(input(f"Enter your {subject} marks (0-100): "))
            except ValueError:
                print("Please enter a number.\n")
                continue

            if not 0 <= marks <= 100:
                print("Marks out of range! Please enter 0-100.\n")
                continue
            
            students[student_id]["Marks"][subject] = marks
            break 
        
    print("Marks added successfully!\n")     
 
# ================================= VIEW STUDENT FUNCTION ================================
def view_students():
    if not students:
        print("No student found!")
        return
    print("\n----------- Student list -----------\n")
    for id, student in students.items():
        print(f"\nStudent ID = {id}\n")

        for key, value in student.items():
            print(f"{key} : {value}") 

# ================================ CALCULATE AVG FUNCTION ================================
def calculate_average():
    student_id = input("Enter student ID to find average: ").upper()
    if student_id not in students:
        print("Student ID not found!")
        return

    marks = students[student_id]["Marks"]

    if not marks:
        print("Marks not found!")
        return 

    average = sum(marks.values()) / len(marks)
    print(f"\nStudent ID: {student_id}")
    print(f"Average: {average:.2f}")

        
# ===================================== FIND TOPPER ======================================
def find_topper():
    highest_avg = -1
    topper = None 

    for student_id , student in students.items():
        marks = student["Marks"]

        if not marks:
            print(f"{student['Name']}'s marks not found!")
            continue

        average = sum(marks.values()) / len(marks)

        if average > highest_avg:
            highest_avg = average
            topper = student_id
    if topper is None:
        print("no topper found!")
        return
    
    print(f"\nTopper: {students[topper]["Name"]}")
    print(f"Average: {highest_avg:.2f}")
   

# =============================== SEARCH STUDENT FUNCTION ================================
def search_student():
    student_id = input("Enter student ID: ").upper()

    if student_id in students:
        print(f"\nStudent ID = {student_id}")

        student = students[student_id]

        for key, value in student.items():
            print(f"{key} : {value}")
    else:
        print("Student not found!\n") 

# ================================ DISPLAY GRADE FUNCTION ================================
def display_grade():
    print("-------------------- STUDENT GRADES --------------------")
    for student_id , student in students.items():
        marks = student["Marks"]

        if not marks:
            print(f"ID: {student_id} | Name: {student['Name']} | Grade: N/A")
            continue

        average = sum(marks.values()) / len(marks) 
        if average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 50:
            grade = "D"    
        else:
            grade = "F"

        print(f"ID: {student_id} | Name: {student['Name']} | Grade: {grade}")

# ==================================== EXIT FUNCTION =====================================
def exit_program():
    print("Exiting....")

# ==================================== MAIN FUNCTION ====================================
def main():
    is_running = True

    while is_running:
        print("\n--- STUDENT GRADE MANAGER ---\n")
        print("1. Add Student       ")
        print("2. Add Marks         ")
        print("3. View Students     ")
        print("4. Calculate Average ")
        print("5. Find Topper       ")
        print("6. Search Student    ")
        print("7. Display Grade     ")
        print("8. Exit              ")
        print("------------------------------\n")

        choice = input("Enter your choice (1-8): ")
            
        if choice not in ("1", "2", "3", "4", "5", "6", "7", "8"):
            print("Invalid choice! Please choose from 1 to 8.")
            continue

        match choice:
            case "1":
                add_student()
            case "2":
                add_marks()
            case "3":
                view_students()
            case "4":
                calculate_average()
            case "5":
                find_topper()
            case "6":
                search_student()
            case "7":
                display_grade()
            case "8":
                exit_program()
                is_running = False    

        time.sleep(0.5)

if __name__ == '__main__':
    main()                         