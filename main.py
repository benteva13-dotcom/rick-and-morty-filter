import requests
import csv

url = "https://rickandmortyapi.com/api/character"
results = []

while url:
    response = requests.get(url)
    data = response.json()

    for character in data["results"]:
        species_ok = character["species"] == "Human"
        status_ok = character["status"] == "Alive"
        origin_name = character["origin"]["name"]
        origin_ok = "Earth" in origin_name

        if species_ok and status_ok and origin_ok:
            results.append(character)

    url = data["info"]["next"]

print("Found:", len(results))

# יצירת קובץ CSV
with open("characters.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "status", "species", "origin", "location", "image"])

    for c in results:
        writer.writerow([
            c["name"],
            c["status"],
            c["species"],
            c["origin"]["name"],
            c["location"]["name"],
            c["image"]
        ])

print("CSV file created!")