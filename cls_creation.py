class Student:
    def read(self):
        self.name=input("Enter a name:")
        self.rno=int(input("Enter a roll number:"))
        self.prgm=input("Enter a programme:")
        self.course=input("Enter a course:")
    def show(self):
        print(f"Name",{self.name})

s1=Student()
s1.read()
s1.show()
    
    
    
