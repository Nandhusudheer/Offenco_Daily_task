# Which method can be used to create a dictionary from keys = ["one", "two", "three"] withevery key having the default value 0 ?

 
keys = {"one", "two", "three"} 
result = dict.fromkeys(keys,0)
print(result)