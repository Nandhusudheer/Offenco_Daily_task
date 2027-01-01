# What are two ways to remove a specific key from a dictionary?

student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

student.pop("name")
print(student)

student1 = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

student1.popitem()
print(student1)