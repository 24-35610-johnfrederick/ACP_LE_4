import os

doc_path = os.path.expanduser("~/Documents")
print(f"Records will be saved or read from: {doc_path}\n")

def register_student():
    print("1. Register Student")

    student_no = input("Enter Student No.: ").strip()
    if not student_no:
        print("Student Number cannot be empty. Returning to main menu.")
        return

    last_name = input("Enter Last Name: ").strip()
    first_name = input("Enter First Name: ").strip()
    middle_initial = input("Enter Middle Initial (optional): ").strip().upper()
    program = input("Enter Program: ").strip().upper()
    age = input("Enter Age: ").strip()
    gender = input("Enter Gender: ").strip()
    birthday = input("Enter Birthday (MM/DD/YYYY): ").strip()
    contact_no = input("Enter Contact No.: ").strip()

    data = [
        f"Student No.: {student_no}",
        f"Full Name: {last_name}, {first_name} {middle_initial}.",
        f"Program: {program}",
        f"Age: {age}",
        f"Gender: {gender}",
        f"Birthday: {birthday}",
        f"Contact No.: {contact_no}",
    ]

    file_name = f"{student_no}.txt"
    file_path = os.path.join(doc_path, file_name)

    try:
        with open(file_path, "w") as f:
            for line in data:
                f.write(line + "\n")
        print(f"Successfully registered student {student_no}!")
        print(f"File saved to: {file_path}")
    except IOError as e:
        print(f"An error occurred while writing the file: {e}")


def open_student_record():
    print("2. Open Student Record")
    
    student_no = input("Enter Student No. to open: ").strip()
    if not student_no:
        print("Student Number cannot be empty. Returning to main menu.")
        return

    file_name = f"{student_no}.txt"
    file_path = os.path.join(doc_path, file_name)

    try:
        with open(file_path, "r") as f:
            print(f"Student Record ({student_no})")
            for line in f:
                print(line.strip()) 
            
    except FileNotFoundError:
        print(f"Student record for {student_no} not found.")
    except IOError as e:
        print(f"An error occurred while reading the file: {e}")

def main_menu():
    while True:
        print("\n==================================")
        print("Student Records Management System")
        print("==================================")
        print("1. Register Student")
        print("2. Open Student Record")
        print("3. Exit")
        print("----------------------------------")

        choice = input("Enter your choice (1, 2, or 3): ").strip()

        if choice == '1':
            register_student()
        elif choice == '2':
            open_student_record()
        elif choice == '3':
            print("Thank you for using the Student Records System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main_menu()
