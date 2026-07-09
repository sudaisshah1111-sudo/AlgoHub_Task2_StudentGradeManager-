from student import Student, HonorsStudent
from grade_utils import grade_letter, class_average


def main():
    students = []

    while True:
        print("\n--- Student Grade Manager ---")
        print("1. Add Student")
        print("2. Add Grade")
        print("3. View All Students")
        print("4. View Class Average")
        print("5. Exit")
        choice = input("Enter choice: ")
        choice = choice.strip()

        if choice == "1":
            name = input("Enter name: ")
            roll_no = input("Enter roll number: ")
            is_honors = input("Is this an honors student? (y/n): ").lower()

            if is_honors == "y":
                s = HonorsStudent(name, roll_no)
            else:
                s = Student(name, roll_no)

            students.append(s)
            print(f"{name} added!")

        elif choice == "2":
            roll_no = input("Enter roll number: ")
            found = next((s for s in students if s.roll_no == roll_no), None)

            if found:
                grade = float(input("Enter grade: "))
                found.add_grade(grade)
                print("Grade added!")
            else:
                print("Student not found.")

        elif choice == "3":
            if not students:
                print("No students added yet.")
            for s in students:
                letter = grade_letter(s.average())
                print(f"{s}  -> Letter Grade: {letter}")

        elif choice == "4":
            print(f"Class Average: {class_average(students):.2f}")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()