fruit={"banana", "apple", "avocado", "orange", "banana", "orange"}
print(fruit)
fruit.add("strawberry")
print(fruit)
fruit.remove("orange")
print(fruit)
fruit.remove("apple")
print(fruit)
fruit.discard("orange")
print(fruit)

A={1,2,3,4,5,6}
B={7,8,3,4,5,0}
C={3,4,5}
D={2,9,10}
print(A)
print(B)
print(A.union(B)) # union
print(A | B) # union
print(A&B) # intersection
print(A-B) # difference between A and B
print(B-A) #difference between B and A
print(C.issubset(A))
print(C.issubset(B))
print(D.issubset(A))
print(D.issubset(B))


print(A | fruit)
print(A & fruit)

