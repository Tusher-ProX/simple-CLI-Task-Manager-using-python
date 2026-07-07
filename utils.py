from task_model import Task, TaskStatus, TaskID

def task_status():
    print("Select Task Status\n1. Done\n2. In Progress\n3. NOT Done")
    op = input("Enter(1-3) (Optional): ").strip()

    try:
        op = int(op)
    except ValueError:
        op = None

    if(op == 1):
        return TaskStatus.Completed
    elif(op == 2):
        return TaskStatus.In_progress
    else:
        return TaskStatus.PENDING

def input_task():
    title = input("Enter Task Name: ").strip()
    while title == "":
        print("Task Name Cannot be Empty...")
        title = input("Enter Task Name: ").strip()

    description = input("Enter Description: ").strip()
    if(description == ''):
        description = None

    task = Task(title=title, description=description)
    return task

def input_id():
    try:
        input_id = TaskID(id=input("Enter Task id: ").strip()).model_dump()
    except Exception as e:
        print("Invalid Number")
        input_id = TaskID(id=input("Enter Task id: ").strip()).model_dump()

    input_id = input_id['id']
    return input_id