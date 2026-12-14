class Calculator():
    def add(self,a,b):
        print("Addition of",a,"&",b, "is: ", a+b)
    def substraction(self,a,b):
        print("Substraction of",a,"&",b,"is: ", a-b)
    def multiply(self,a,b):
        print("Multiplication of",a,"&",b,"is: ", a*b)
    def divide(self,a,b):
        print("Division of",a,"&",b,"is: ", a/b)

c1=Calculator()
c1.add(5,3)
c1.substraction(5,3)
c1.multiply(5,3)
c1.divide(5,3)