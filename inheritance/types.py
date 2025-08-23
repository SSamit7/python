class Staff:
    def __init__(self):
        self.name = ""
        self.code = 0

    def set_data(self):
        self.name = input("Enter Name of Staff: ")
        self.code = int(input("Enter a code of staff: "))

    def display(self):
        print(f"Name of Staff is {self.name} and has code no of {self.code}")


class Teacher(Staff):
    def __init__(self):
        super().__init__()
        self.subject = ""
        self.salary = 0

    def get_data(self):
        super().set_data()
        self.subject = input("Subject of Teacher: ")
        self.salary = int(input("Enter a salary of teacher: "))

    def display(self):
        super().display()
        print(f"Teacher teaches {self.subject}")
        print(f"Salary of teacher is {self.salary}")


class Typist(Staff):
    def __init__(self):
        super().__init__()
        self.word_per_min = 0

    def set_data(self):
        super().set_data()
        self.word_per_min = int(input("The words per minute or speed of typist: "))

    def display(self):
        super().display()
        print(f"The words per minute or speed of typist is {self.word_per_min}")


class Satffs(Staff):
    def __init__(self):
        super().__init__()

    def set_data(self):
        super().set_data()

    def display(self):
        super().display()


# Main function to create objects and display details
# if __name__ == "__main__":
    # Example of using Teacher class
    teacher = Teacher()
    teacher.get_data()
    teacher.display()

    # Example of using Typist class
    typist = Typist()
    typist.set_data()
    typist.display()
