"""class Student:
    def __init__(self,name,rno,prgm,course):
        self.name=name
        self.rno=rno
        self.prgm=prgm
        self.course=course
        
    def display(self):
        print(self.name, self.rno, self.prgm, self.course)

s1=Student("Ramu",121,"Python","Mca")
s1.display()"""



class Student:
    def __init__(self,name,roll_no,course,phone_no):
        self.name = input("enter your name:")
        self.roll_no =input("enter your roll number:")
        self.course = input("enter your course:")
        self.phone_no =int(input("enter your phone number:"))
    def display(self):
        print(self.name,self.roll_no,self.course,self.phone_no)
"""s1=Student()
s1.display()"""
s2=Student(45,66,37,99)
s2.display()
