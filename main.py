import random
import os

def ensure_files_exist():
    if not os.path.exists('classes.txt'):
        with open('classes.txt', 'w') as f:
            pass
    if not os.path.exists('students.txt'):
        with open('students.txt', 'w') as f:
            pass

def get_class_index(class_id):
    index = 0
    if not os.path.exists('classes.txt'):
        return -1
    with open('classes.txt', 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if parts and parts[0] == str(class_id):
                return index
            index += 1
    return -1

def admin_login_flow():
    username = input("Enter admin username: ")
    password = input("Enter admin password: ")
    
    if username.lower() == 'admin' and password.lower() == 'admin':
        admin_panel()
    else:
        print("Invalid credentials.")

def admin_panel():
    while True:
        print("\n--- ADMIN PANEL ---")
        print("1. Add Class")
        print("2. Show All Classes")
        print("3. Delete Class")
        print("4. Show Class Students")
        print("5. Back to Main Menu")
        
        choice = input("Enter choice: ")
        
        if choice == '1':
            add_class()
        elif choice == '2':
            show_all_classes()
        elif choice == '3':
            delete_class()
        elif choice == '4':
            show_class_students()
        elif choice == '5':
            break

def add_class():
    class_name = input("Enter class name: ")
    teacher_name = input(f"Enter teacher name for {class_name}: ")
    class_id = str(random.randint(1000, 9999))
    
    if get_class_index(class_id) == -1:
        line = f"{class_id},{class_name},{teacher_name}\n"
        with open('classes.txt', 'a') as f:
            f.write(line)
        
        with open(f'{class_id}.txt', 'w') as f:
            pass
            
        print(f"Class added successfully. ID: {class_id}")
    else:
        print("Error: Class ID collision. Try again.")

def show_all_classes():
    if not os.path.exists('classes.txt'):
        print("No classes found.")
        return

    print("\n--- Class List ---")
    with open('classes.txt', 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) >= 3:
                print(f"ID: {parts[0]} | Name: {parts[1]} | Teacher: {parts[2]}")

def delete_class():
    class_id = input("Enter Class ID to delete: ")
    if get_class_index(class_id) == -1:
        print("Class not found.")
        return

    temp_file = 'temp_classes.txt'
    found = False
    with open('classes.txt', 'r') as f, open(temp_file, 'w') as temp:
        for line in f:
            parts = line.strip().split(',')
            if parts[0] == class_id:
                found = True
            else:
                temp.write(line)
    
    os.remove('classes.txt')
    os.rename(temp_file, 'classes.txt')
    
    if os.path.exists(f'{class_id}.txt'):
        os.remove(f'{class_id}.txt')
        
    if found:
        print("Class deleted successfully.")

def show_class_students():
    class_id = input("Enter Class ID: ")
    if not os.path.exists(f'{class_id}.txt'):
        print("Class not found or no students enrolled.")
        return
        
    print(f"\n--- Students in Class {class_id} ---")
    with open(f'{class_id}.txt', 'r') as f:
        content = f.read()
        if not content:
            print("No students yet.")
        else:
            print(content)

def student_login_flow():
    username = input("Username: ")
    password = input("Password: ")
    
    found = False
    student_name = ""
    student_id = ""
    
    with open('students.txt', 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) == 4:
                if parts[2] == username and parts[3] == password:
                    student_id = parts[0]
                    student_name = parts[1]
                    found = True
                    break
    
    if found:
        student_panel(username, password, student_name, student_id)
    else:
        print("Invalid username or password.")

def student_panel(username, password, name, student_id):
    while True:
        print(f"\n--- STUDENT PANEL ({name}) ---")
        print("1. Show All Available Classes")
        print("2. My Classes")
        print("3. Enroll in Class")
        print("4. Logout")
        
        choice = input("Enter choice: ")
        
        if choice == '1':
            show_all_classes()
        elif choice == '2':
            show_my_classes(username)
        elif choice == '3':
            enroll_class(username, password, name, student_id)
        elif choice == '4':
            break

def show_my_classes(username):
    filename = f"enroll_{username}.txt"
    if not os.path.exists(filename):
        print("You have not enrolled in any classes yet.")
        return
        
    print("\n--- My Classes ---")
    with open(filename, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) >= 3:
                print(f"Class: {parts[1]} | Teacher: {parts[2]} | ID: {parts[0]}")

def enroll_class(username, password, student_name, student_id):
    class_id = input("Enter Class ID to enroll: ")
    class_idx = get_class_index(class_id)
    
    if class_idx == -1:
        print("Class not found.")
        return

    class_info = ""
    with open('classes.txt', 'r') as f:
        lines = f.readlines()
        if class_idx < len(lines):
            class_info = lines[class_idx]
    
    if not class_info:
        print("Error retrieving class info.")
        return

    enroll_file = f"enroll_{username}.txt"
    
    already_enrolled = False
    if os.path.exists(enroll_file):
        with open(enroll_file, 'r') as f:
            if class_id in f.read():
                already_enrolled = True
    
    if already_enrolled:
        print("You are already enrolled in this class.")
        return

    with open(enroll_file, 'a') as f:
        f.write(class_info)
        
    with open(f'{class_id}.txt', 'a') as f:
        f.write(f"{student_name},{student_id}\n")
        
    parts = class_info.strip().split(',')
    print(f"Successfully enrolled in {parts[1]}.")

def student_register():
    while True:
        try:
            student_id = input("Enter Student ID (5 digits): ")
            if len(student_id) == 5 and student_id.isdigit():
                break
            else:
                print("ID must be exactly 5 digits.")
        except ValueError:
            print("Invalid input.")

    name = input("Enter Name: ")
    username = input("Choose Username: ")
    password = input("Choose Password: ")
    
    line = f"{student_id},{name},{username},{password}\n"
    
    with open('students.txt', 'a') as f:
        f.write(line)
        
    with open(f"enroll_{username}.txt", 'w') as f:
        pass
        
    print("Registration successful! Logging you in...")
    student_panel(username, password, name, student_id)

def main_menu():
    ensure_files_exist()
    while True:
        print("\n=== UNIVERSITY MANAGEMENT SYSTEM ===")
        print("1. Admin Login")
        print("2. Student Login")
        print("3. Student Register")
        print("4. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == '1':
            admin_login_flow()
        elif choice == '2':
            student_login_flow()
        elif choice == '3':
            student_register()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main_menu()
