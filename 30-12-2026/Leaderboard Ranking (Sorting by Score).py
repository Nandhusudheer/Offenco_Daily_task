players = [("kiran", 1450), ("divya", 2100), ("rohit", 1890)]
temp =[]
for username, score in players:
    temp.append((score,username))

temp.sort(reverse = True)

result = []
for score, username in temp:
    result.append((username,score))
print(result)