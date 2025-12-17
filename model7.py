import os
os.system('cls')


# 1. Dictionary med en bil
car = {
    "märke": "Volvo",
    "modell": "XC60",
    "år": 2020
}

# 2. Skriv ut all data
print(car["märke"])
print(car["modell"])
print(car["år"])

# 3. Flera dictionaries i en lista
cars = [
    {"märke": "Volvo", "modell": "XC60", "år": 2020},
    {"märke": "Tesla", "modell": "Model 3", "år": 2022}
]

# 4. Skriv ut alla bilar snyggt
for car in cars:
    print(f"{car['märke']} {car['modell']} ({car['år']})")

# 5. Lägg till bil
cars.append({"märke": "BMW", "modell": "X5", "år": 2019})

# 6. Ta bort bil
cars.pop(0)

# 7. Ändra bil
cars[0]["år"] = 2023

# 8. Överkurs: dictionary i dictionary
cars_dict = {
    "bil1": {"märke": "Volvo", "modell": "XC60"},
    "bil2": {"märke": "Tesla", "modell": "Model Y"}
}

"""
Fördel:
- Lätt att hitta bil med nyckel

Nackdel:
- Mindre flexibelt än lista
"""
