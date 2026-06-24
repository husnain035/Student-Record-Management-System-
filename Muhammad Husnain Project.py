class Node:
    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name
        self.next = None


class StudentLinkedList:
    def __init__(self):
        self.head = None

    def add_student(self):
        roll_no = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")

        new_node = Node(roll_no, name)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

        print("Student added successfully.")

    def delete_student(self):
        roll_no = input("Enter Roll Number to delete: ")

        current = self.head
        previous = None

        while current:
            if current.roll_no == roll_no:
                if previous:
                    previous.next = current.next
                else:
                    self.head = current.next

                print("Student record deleted.")
                return

            previous = current
            current = current.next

        print("Student not found.")

    def search_student(self):
        roll_no = input("Enter Roll Number to search: ")

        current = self.head

        while current:
            if current.roll_no == roll_no:
                print("\nStudent Found")
                print("Roll Number:", current.roll_no)
                print("Name:", current.name)
                return

            current = current.next

        print("Student not found.")

    def display_students(self):
        if self.head is None:
            print("No student records available.")
            return

        current = self.head

        print("\nStudent Records")
        print("-" * 30)

        while current:
            print("Roll Number:", current.roll_no)
            print("Name:", current.name)
            print("-" * 30)
            current = current.next


students = StudentLinkedList()

while True:
    print("\n===== Student Record Management System =====")
    print("1. Add Student")
    print("2. Delete Student")
    print("3. Search Student")
    print("4. Display Students")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        students.add_student()

    elif choice == "2":
        students.delete_student()

    elif choice == "3":
        students.search_student()

    elif choice == "4":
        students.display_students()

    elif choice == "5":
        print("Program Closed.")
        break

    else:
        print("Invalid Choice.")