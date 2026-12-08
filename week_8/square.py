import matplotlib.pyplot as plt

def square():
    x = [1,1,6,6,1]
    y = [1,6,6,1,1]
    plt.plot(x, y, "bo-")

def triangle():
    x = [2,5,3.5,2]
    y = [2,2,5,2]
    plt.plot(x, y, "ro-")

square()
triangle()
plt.xlabel("x")
plt.ylabel("y")
plt.show()
