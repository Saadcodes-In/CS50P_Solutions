students = [
    {"name" : "Hamza", "house" : "Dhoke Hassu"},
    {"name" : "Saad", "house" : "Dhoke Hassu"},
    {"name" : "Hamid", "house" : "Qasimabad"},
    {"name" : "Tayyab", "house" : "British Colony"}
]
houses = set()
for student in students:
    if student["house"] not in houses:
        houses.add(student["house"])
for house in houses:
    print(house)
    