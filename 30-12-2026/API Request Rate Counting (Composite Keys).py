logs = [("GET", "/home"), ("POST", "/login"), ("GET", "/home"), ("GET", "/items"),
("GET", "/home")]

count = {}

for log in logs:
    if log in count:
        count[log]+=1
    else:
        count[log] = 1
print(count)

