# If you copy d1 = {"a": 1} using d2 = d1.copy() and then set the value of d1["a"] ?d2["a"] = 99 , what will be the value of d1["a"] ?


d1 = {"a": 1}
d2 = d1.copy()
d2["a"] = 99

d1["a"] 
print(d1)