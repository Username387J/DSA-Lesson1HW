class People:
    def __init__(self,name,height,weight,age):
        self.name=name
        self.height=height
        self.weight=weight
        self.age=age
    
    def getHeight(self):
        print(self.height)
    
    def setHeight(self,newHeight):
        self.height=newHeight
        print(self.height)

    def userInput(self):
        self.age=input("What is your age ")
        print(self.age)

person1=People("Joshua",180,75,25)
person1.getHeight()
person1.setHeight(185)
person1.userInput()

person2=People("Daniel",165,60,30)
person2.getHeight()
person2.setHeight(170)
person2.userInput()

person3=People("Chris",170,68,28)
person3.getHeight()
person3.setHeight(175)
person3.userInput()

