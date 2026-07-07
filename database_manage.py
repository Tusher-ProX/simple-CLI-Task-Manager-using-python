import os, json

def is_fileExist():
    if not os.path.exists("task.json"):
        with open('task.json', "w") as file:
            json.dump({}, file, indent= 4)

def load_tasks():
    try:
        with open("task.json", 'r') as file:
            return json.load(file)  
    except (json.JSONDecodeError, FileNotFoundError):
        return {}
    
def create_task(id, data):
    tasks = load_tasks()
    tasks[str(id)] = data
    print("Task Added Successfully\n")
    with open("task.json", "w") as file:
        json.dump(tasks, file, indent=4)
    
def dump_task(id, data = None, status = None):
    tasks = load_tasks()

    if str(id) not in tasks:
        print("Task doesn't Exit\n")
        return

    if(data != None):
        tasks[str(id)] = data
        print("Task Updated Successfully\n")
    elif(status != None):
        tasks[str(id)]["status"] = status
        print("Task Status Marked Successfully\n")
    else:
        del tasks[str(id)]
        print("Task Delete Successfully\n")
    
    with open("task.json", "w") as file:
        json.dump(tasks, file, indent=4)