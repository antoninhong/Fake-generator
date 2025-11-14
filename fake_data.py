# Le but est de générer un fichier csv qui contient des informations avec la librairie Faker
import csv
import os
from faker import Faker
fake = Faker() 

def generate_data(n):
    data = []
    for i in range(n):
        person = {
            "Nom": fake.name(),
            "Date de naissance": fake.date_of_birth(maximum_age=80, minimum_age=18).strftime("%d/%m/%Y"),
            "Pays": fake.country(),
            "Adresse": fake.address().replace("\n", " "),
            "Email": fake.email(),
            "Numero de telephone": fake.phone_number()
        }
        data.append(person)
    return data

number_data = int(input("Combien de données veux-tu générer ? "))

# Génération des données
people = generate_data(number_data)

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
file = os.path.join(script_dir, "fake_data.csv")
with open(file, 'w', newline='', encoding='utf-8') as csvfile:
    champs = ["Nom", "Date de naissance", "Pays", "Adresse", "Email", "Numero de telephone"]
    writer = csv.DictWriter(csvfile, fieldnames=champs)
    writer.writeheader()
    writer.writerows(people)
    
print("Fichier 'fake_data.csv' généré avec succès !")





