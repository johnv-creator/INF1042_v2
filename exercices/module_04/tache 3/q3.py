import random
A = {random.randint(1, 20) for _ in range(10)}
B = {random.randint(1, 20) for _ in range(10)}
print("Union :", sorted(A | B))
print("Intersection :", sorted(A & B))
print("Différence :", sorted(A - B))