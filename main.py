class person:

    def __init__(self,name,ID):
        self.name = name
        self.ID = ID

    def Display(self):
        print("The employe name is", self.name)
        print("The employe ID is ",self.ID)

class Employe(person):
    
    def __init__(self,name,ID,salary,post):
        person.__init__(self,name,ID,)

        self.salary = salary
        self.post = post

    
    def Display2(self):
        person.Display(self)
        print("The employe salary is ", self.salary)
        print("The employe post is",self.post)
obj = Employe("Sam",19932,100000,"Project Manager")
obj.Display2()