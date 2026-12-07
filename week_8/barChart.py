import matplotlib.pyplot as plt

months=["Jan", "Feb", "Mar", "Apr", "May"]
sales=[1200,1500,1800,1700,2000]
colors=["red","blue","green","orange","purple"]
#store the bar container and pass the list of colors
bars=plt.bar(months,sales,color=colors)
#palces each bar exact sales value right above it
plt.bar_label(bars)

plt.title("Sales by Month")
plt.xlabel("Month")
plt.ylabel("Sales")
#diferent color bar

plt.show()

