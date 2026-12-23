'''
University Management System using OOP
----> It allows administrators to manage students,courses ad faculty members.
The System should allow students to enroll in courses,
view their course schedules and check their grades...
Faculty members should be able to view their course assignements and student roasters...
'''
#Define the classes
class University:
    num_universities=0   #classvariable
    def __init__(self,name):
        self.name=name
        self.departments=[]
        University.num_universities+=1 #increment class variable
        #Instance method
        def add_department(self,department):
            self.departments.append(department)
        @classmethod
        def get_num_universities(cls):
            return cls.num_universities
#univ=University("Andhra University")
#univ.add_department("CSE")
#print(univ.name,univ.departments)
class Department:
    def __init__(self,name,university):
        self.name=name
        self.university=university
        self.courses=[]
    def add_course(self,course):
        self.courses.append(course)
    @staticmethod
    def get_department_type():
        return "Academic Department"
