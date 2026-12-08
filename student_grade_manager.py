# simple student grade manager

students = []

# Function to determine the grade based on the mark
def get_grade(mark):
    if mark >= 90:
        return 'A'
    elif mark >= 80:
        return 'B'
    elif mark >= 70:
        return 'C'
    elif mark >= 60:
        return 'D'
    else:
        return 'F'

# Function to get a valid mark from the user
def get_valid_mark():
    while True:
        try:
            mark = float(input("Enter the student's mark (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Mark must be between 0 and 100. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

# Function to add a new student
def add_student():
    while True:
        name = input("Enter the student's name: ")

        if name:
            break
        print ("Name cannot be empty. Please try again.")

    mark = get_valid_mark()
    grade = get_grade(mark)

    student = {
        'name': name,
        'mark': mark,
        'grade': grade
    }
    students.append(student)
    print(f"Student {name} added with mark {mark} and grade {grade}.")

# Function to format the mark for display
def format_mark(mark):
    if mark.is_integer():
        return str(int(mark))  # Convert to int and then to string if mark is a whole number
    return f"{mark:.1f}"  # Format mark to 2 decimal places

# Function to show the results of all students
def show_results():
    if not students:
        print("No students in the system.")
        return

    print("\nStudent Results:")
    print("-" * 40)
    print(f"{'Name':<20}{'Mark':<10}{'Grade':<10}")
    print("-" * 40)

    for student in students:
        mark_display = format_mark(student['mark'])
        print(f"{student['name']:<20}{mark_display: >8}{student['grade']: >6}")
    marks = [student['mark'] for student in students]
    average_mark = sum(marks) / len(marks)
    highest_mark = max(marks)
    lowest_mark = min(marks)

    print("\nStatistics:")
    print(f"Average Mark: {format_mark(average_mark)}")
    print(f"Highest Mark: {format_mark(highest_mark)}")
    print(f"Lowest Mark: {format_mark(lowest_mark)}")

# Main function to run the student grade manager
def main():
    while True:
        print("\nStudent Grade Manager")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == '1':
            add_student()
        elif choice == '2':
            show_results()
        elif choice == '3':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

# Entry point of the program
if __name__ == "__main__":
    main()
