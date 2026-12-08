import csv
import matplotlib.pyplot as plt

with open("customers-100.csv") as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)






