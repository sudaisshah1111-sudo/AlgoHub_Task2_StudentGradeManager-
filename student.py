class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def status(self):
        return "Pass" if self.average() >= 40 else "Fail"

    def __str__(self):
        return f"{self.name} (Roll: {self.roll_no}) - Avg: {self.average():.2f} - {self.status()}"


class HonorsStudent(Student):
    def __init__(self, name, roll_no):
        super().__init__(name, roll_no)
        self.bonus_points = 5

    def average(self):
        base_avg = super().average()
        return base_avg + self.bonus_points