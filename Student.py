class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks  # list of 3 subjects' marks

    def get_average(self):
        avg = sum(self.marks) / len(self.marks)
        print(f"Student: {self.name} | Average: {avg:.2f}")
        return avg

s1 = Student("Riya", [80, 90, 85])
s1.get_average()