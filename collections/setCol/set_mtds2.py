setA = {12, 34,67,4,67,35}
setB = {22, 34,7,4,67,30}
interset_set = setA.intersection(setB)
#print(interset_set)

print(setA & setB)
print(setA | setB )
print(setA - setB)



union_set = setA.union(setB)
print(union_set)

### difference
my_set = setA.difference(setB)
print(my_set)

### difference_update
setA.difference_update(setB)