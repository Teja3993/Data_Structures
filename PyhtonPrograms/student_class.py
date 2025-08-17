class Student:
    def __init__(self,name,roll_no,marks):
        self.name = name
        self.roll_no=roll_no
        self.marks = marks

    def display(self):
        print(self.name)
        print(self.roll_no)
        print(self.marks)

    def average_marks(self):
        return sum(self.marks)/len(self.marks)
    

st1 = Student("Abhi",2025001,[80,60,40,80,100])
st1.display()
print(st1.average_marks())