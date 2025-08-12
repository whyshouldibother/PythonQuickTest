import json

with open("models.json", "r") as file:
    models = json.load(file)
    
print("Select Model")
for i in models:
    print