import sys, json
from database_manage import load_tasks, dump_task, create_task
from utils import input_id, input_task, task_status

def get_maxID():
    tasks = load_tasks()
    if not tasks: 
        return 1
    
    return max(int(k) for k in tasks.keys()) + 1

def add_task():
    task = input_task()
    task.status = task_status()
    id = get_maxID()

    create_task(id, task.model_dump())

def update_task():
    id = input_id()
    task = input_task()
    task.status = task_status()

    dump_task(id, task.model_dump())

def delete_task():
    id = input_id()
    dump_task(id)

def mark_list():
    id = input_id()
    status = task_status()
    dump_task(id, None, status)

def print_task(massage, list_filter=None):
    tasks = load_tasks()

    print(massage)
    isUnavailable = True
    for id in tasks:
        task = tasks[str(id)]
        if(task["status"]) == list_filter or list_filter == None:
            isUnavailable = False
            if(task['description'] != None):
                print(f"Task No: {id}\n{task['title']}\n{task['description']}\n{task['status']}")
            else:
                print(f"Task No: {id}\n{task['title']}\n{task['status']}")

    if(isUnavailable): 
        print("Task NOT Found")
    else:
        print("Task load Finished")

def list_task():
    print_task("Tasks List")

def list_complete_task():
    print_task("Completed Tasks List", "Done")

def list_uncomplete_task():
    print_task("Uncompleted Tasks List", "NOT Done")

def list_InProgress_task():
    print_task("In progress Task List", "In Progress")

def exit_programe():
    print("Programe Finished")
    sys.exit()