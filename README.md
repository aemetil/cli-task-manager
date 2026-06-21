# CLI Task Manager
Un gestionnaire de tâches en ligne de commande écrit en python, sans dépendance externe.

## Fonctionnalités 
- Ajouter une tache
- Lister une tâche avec leur statut
- Marquer une tâche comme terminée
- Supprimer une tâche
>Les données sont persistées dans un fichier JSON local

## Utilisation 
```bash
python3 task.py add "Apprendre FastAPI"
python3 task.py list
python3 task.py done 1
python3 task.py delete 1
```

## Démonstration 
- Manipulation de fichiers et serialisation JSON
- Parsing d'arguments CLI avec `argparse`
- Séparation des responsabilités: storage, logique métier...
- Gestion d'erreur et cas limites

## Stack
Python 3, aucune dépendance externe.
