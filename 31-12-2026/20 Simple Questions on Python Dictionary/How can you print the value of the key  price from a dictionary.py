#How can you print the value of the key "price" from a dictionary? (Write two ways)
dict = {"name":"phone",
        "price": "23000",
        "city" : "Angamaly"}
print(dict["price"])



for key, value in dict.items():
    if key == "price":
        print(value)