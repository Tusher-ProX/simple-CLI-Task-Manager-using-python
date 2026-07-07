from database_manage import is_fileExist
from tasks import *

is_fileExist()

def main():
    print("1. Add Task\n2. Update Task\n3. Delete Task")
    print("4. Mark Task\n5. List of Task\n6. Completed Tasks\n7. In Progress Tasks\n8. Uncomplete Tasks\n9. Exit Programe")

    try:
        choice = int(input("Enter Your choice: "))
    except ValueError:
        print("Invalid Input\n")
        return
    
    switch = {
        1: add_task,
        2: update_task,
        3: delete_task, 
        4: mark_list,
        5: list_task,
        6: list_complete_task,
        7: list_InProgress_task,
        8: list_uncomplete_task,
        9: exit_programe
    }
    switch.get(choice, lambda: print("Invalid Choice"))()

if __name__ == "__main__":       
    while(True):
        main()