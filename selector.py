import json

def selector():
    with open("models.json", "r") as file:
        models = json.load(file)
        
    print("Select Model Family")
    for count, item in enumerate(models):
        print(f"{count}:{item["family"]}")

    family = int(input(f"[0-{len(models)-1}]"))
    print(f"Selected {models[family]["family"]}")

    print("Select Model")
    for count, item in enumerate(models[family]["models"]):
        print(f"{count}:{item['model']}")
    model = int(input(f"[0-{len(models[family]["models"])-1}]"))
    
    return models[family]["models"][model]

if __name__=="__main__":
    print(selector())

