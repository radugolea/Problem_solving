row = 5

for i in range(row,0,-1):
    print(" " * (row - i) + "#" * (2 * i -1))
for i in range(2, row + 1):
    print(" " * (row - i) + "#" * (2 * i -1))