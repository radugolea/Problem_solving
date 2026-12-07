
import matplotlib.pyplot as plt

def display_line(x,y):
    plt.plot(x,y, "o-")
    plt.xlabel("x values")
    plt.ylabel("y values")
    plt.title("Line Plot")
    plt.grid(True)
    plt.show()

def run_task1():
    x_values= [1,2,3,4,5]
    y_list=[1,4,9,16,25]
    display_line(x_values,y_list)

run_task1()