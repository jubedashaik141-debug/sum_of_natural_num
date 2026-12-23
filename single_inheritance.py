class person:
    def pread(self):
        self.name="aditya"
        self.age=20
    def pshow(self):
        print(self.name,self.age)


class student(person):
    def sread(self):
        self.grp="mac"
    def sshow(self):
        print(self.grp)

s=student()
s.pread()
s.pshow()
s.sread()
s.sshow()
