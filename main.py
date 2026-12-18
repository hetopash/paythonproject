class person:
    def __init__(self,name,age):
      self.name = name
      self.age = age
    def show(self):
       print("Name", self.name)
       print("age", self.age)
class Student(person):
    def __init__(self, name, age,marks):
       super().__init__(name, age)
       self.marks = marks
    def show_student(self):
        print("Name", self.name)
        print("Age", self.age)
        print("Marks", self.marks)

s1 = Student("het",20,90)
s1.show_student()
p1 = person("hello",10)
p1.show()
s1.show_student()
