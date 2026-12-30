#base class-a class which inherits propeety to another class also called as base class also called parents class
#Derived class-class ion which the props are inherited is derived class or child class

'''Single level inheritance'''
#syntax - 
#  class derived-class(base class):
# ------------------------------------
# -------------------------------------


class College:#parent class
    def college_name(self):#member function of college
        print("Moddern college")
        
class Student(College):#child class
    def student_info(self):#member function
        print("Name: Ekta Wadurkar")
        print("Branch: Computer Science")

obj=Student() #object create child class
obj.college_name()
obj.student_info()


