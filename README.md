

### Quick terminal test
```bash
python3 -c "
from storage import load_tasks, save_tasks
save_tasks([{'id': 1, 'title': 'test', 'done': False}])
print(load_tasks())
"
```
