import csv
import json

def leer_usuarios_csv():
    with open('data/users.csv',newline='') as file:
        reader = csv.DictReader(file)
        return list(reader)

data=leer_usuarios_csv()
print(data)