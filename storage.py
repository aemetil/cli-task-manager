# python modules importation
import os  # interact with file system
import json # read & write json files

FILE_PATH = "tasks.json" # constant file name, to stock tasks


def load_tasks() -> list[dict]:
    # charge les tâches depuis le fichier json
    # si le fichier n'existe pas, retourne une liste vide
    if not os.path.exists(FILE_PATH):
        return []

    with open(FILE_PATH, "r") as f:
        return json.load(f)


def save_tasks(tasks: list[dict]) -> None:
    # sauvegarde la liste complète des tasks dans le fichier JSON
    with open(FILE_PATH, "w") as f:
        json.dump(tasks, f, indent=2)
