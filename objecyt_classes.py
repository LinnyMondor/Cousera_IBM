# class Graph(object):
#     id=80
#     def __init__(self,id):
#         self.id=id
       

# G1=Graph(200)
# print(G1.id)

                #        ************************************
                #        CREATING A STUDENT MANAGEMENT SYSTEM
                #        ************************************
# class Student(object):
#     def __init__(self, name, age, course):
#         self.name = name
#         self.age = age
#         self.course = course

#     def display_attributes(self):
#         print(f"{self.name} is majoring in {self.course}, and is {self.age} years old")

#     def average_marks(self, marks): 
#         self.marks = marks
#         sum = 0
#         for i in marks:
#             sum = + i   

#         #average = round(sum/len(marks) , 2)

#         try:
#              average = round(sum/len(marks) , 2)
#         except ZeroDivisionError:
#             print("Key in the marks of the student")    
#         else:
#             print(f'The average of {self.name} is {average}')
#         #return average

# S1 = Student('Linet', 21, 'Artificial Intelligence')    
# S2 = Student('Achieng', 27, 'Data Science')    

# # print(f"One student is {S1.name} and is studying {S1.course}")
# # print(f"The other student is {S2.name} and she`s studying {S2.course}")
# S1.display_attributes()
# S1.average_marks([])

                    #    *****************************************************
                    #    UNDERSTANDING INSTANCE VARIABLES AND CLASS VARIABLES
                    #    *****************************************************

# class Student(object):
#     university = "Egerton University"
#     def __init__(self, name):
#         self.name = name
#         #self.university = university
#     def display(self):
#         print(f"{self.name} is a student in {self.university}")


# S1=Student('Valencia', 'Moi international')
# S1.university = 'thailand'
# S1.display()

                    #    *****************************************************
                    #              BANK ACCOUNT SIMULATOR
                    #    *****************************************************
class BankAccountSimulator(object):
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance









