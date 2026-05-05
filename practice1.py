class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.__marks = {}   # encapsulated (private)

    # Add marks (Encapsulation)
    def add_marks(self, subject, mark):
        self.__marks[subject] = mark

    # Calculate average
    def calculate_average(self):
        total = sum(self.__marks.values())
        return total / len(self.__marks)

    # Calculate grade
    def calculate_grade(self, avg):
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 50:
            return "C"
        else:
            return "Fail"

    # Generate report (Abstraction)
    def generate_report(self):
        print("\n----- Report Card -----")
        print(f"Name: {self.name}")
        print(f"Roll No: {self.roll_no}")

        print("\nMarks:")
        for sub, mark in self.__marks.items():
            print(f"{sub}: {mark}")

        avg = self.calculate_average()
        grade = self.calculate_grade(avg)

        print(f"\nAverage: {avg:.2f}")
        print(f"Grade: {grade}")

        if avg >= 50:
            print("Result: Pass")
        else:
            print("Result: Fail")


# ---- Main Program ----
s = Student("Thanush", 101)

s.add_marks("Math", 85)
s.add_marks("Science", 78)
s.add_marks("English", 90)

s.generate_report()