

#syntax-
#        class grandfather:
#        -------------------
#        -------------------
#        class father(grandfather):
#        ------------------------
#        ------------------------
#        class child(father):
# 
#        -----------------------

class College: #first class first-level
    def college_name(self):
        print("Modern college")
class Student(College):#second class second level
    def student_info(delf):
        print("Name: Ekta Wadurkar")
        print("Branch: Computer Science")

class Exam(Student):#child class
    def subject(self):
        print("Sub1:: System Design")
        print("Sub2: Maths")
        print("Sub3: Python")

obj=Exam()
obj.college_name()
obj.student_info()
obj.subject()