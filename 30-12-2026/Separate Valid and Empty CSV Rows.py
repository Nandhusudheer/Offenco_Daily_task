csv_rows = [(), ("id", "name"), (), ("1", "Alice"), ("2", "Bob"), ()]

updated =[] 

for i in csv_rows:
    if i != ():
        updated.append(i)
print(updated)