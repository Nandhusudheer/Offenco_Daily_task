checks = [(200, "OK"), (404, "Not Found"), (500, "Server Error")]

for status_code, message in checks:
    print([status_code], message , end = " ")