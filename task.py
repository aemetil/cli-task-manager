import argparse
from storage import load_tasks, save_tasks

def get_next_id(tasks:list[dict]) -> int:
    """génère un ID unique en prenant le max des IDs existants + 1"""
    if not tasks:
        return 1
    return max(t["id"] for t in tasks) + 1

def add_task(title: str) -> None:
    tasks = load_tasks()
    task = {
        "id": get_next_id(tasks),
        "title": title,
        "done": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅Tâche ajoutée : [{task['id']}] {task['title']}")

def list_tasks() -> None:
    tasks = load_tasks()
    if not tasks:
        print("Aucune tâche pour l'instant.")
        return
    for t in tasks:
        status = "✓" if t["done"] else "⭕️"
        print(f" {status} {t['id']} {t['title']}")

def complete_task(task_id: int) -> None:
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"✓ Tâche [{task_id}] marquée comme faite.")
            return
        print(f"❌Aucune tâche l'ID {task_id}.")

def delete_task(task_id: int) -> None:
    tasks = load_tasks()
    filtered = [t for t in tasks if t["id"] != task_id]
    if len(filtered) == len(tasks):
        print(f"❌Aucune tâche avec l'ID {task_id}")
        return
    save_tasks(filtered)
    print(f"🗑️ Tâche [{task_id}] supprimée.")


# --- CLI avec argparse ---
parser = argparse.ArgumentParser(description="CLI Task Manager")
subparsers = parser.add_subparsers(dest="command")

subparsers.add_parser("list")

p_add = subparsers.add_parser("add")
p_add.add_argument("title", type=str)

p_done = subparsers.add_parser("done")
p_done.add_argument("id", type=int)

p_delete = subparsers.add_parser("delete")
p_delete.add_argument("id", type=int)

args = parser.parse_args()

if args.command == "add":
    add_task(args.title)
elif args.command == "list":
    list_tasks()
elif args.command == "done":
    complete_task(args.id)
elif args.command == "delete":
    delete_task(args.id)
else:
    parser.print_help()
