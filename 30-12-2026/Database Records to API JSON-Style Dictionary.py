db_rows = [(101, "anu@company.com"), (102, "rahul@company.com"), (103, "meera@company.com")]

for user_id, email in db_rows :
    print({user_id : email}, end = " ")
