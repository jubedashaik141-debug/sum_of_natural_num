class person:
    def __init__(self,age):
        self.age=age

    def pshow(self):
        print(self.age)

class student(person):
    def __init__(self,rno,age):
        self.rno=rno
        super().__init__(age)
    def sshow(self):
        print(self.rno)

s=student(111,20)
s.pshow()
s.sshow()
