def task():
    tasks = []
    print(" -----welcome to todo list-------")

    totaltask = int(input("enter how many task you want to add = "))
    for i in range(1, totaltask +1):
        taskname = input(f"enter task {i} = ")
        tasks.append(taskname)

    print(f"today's tasks are {tasks}")    

while true:
    operation = int(input("enter 1-add\n 2-update\n 3-delete\n 4-view\n 5--exit /stop/"))
    if operation == 1:
        add = input("enter the task you want to add = ")
        tasks.append(add)
        print(f"task {add} is added successfully")

    elif operation == 2:
        updateval= input("enter the name of the task you want to update = ")
        if updateval in tasks :
            up = input ("enter the new task = ")
            ind = tasks.index(updateval)
            tasks[ind] = up 
            print(f"update task {up}")

    elif operation == 3:
        deleteval = input("enter the task you want to delete = ")
        if deleteval in the tasks:

            ind = tasks.index(deleteval)
            del tasks[ind]
            print(f"task {deleteval} has been deleted = ")

    elif operation == 4:
        print(f"total tasks = {len(tasks)}")
        print(f"tasks = {tasks}")

    elif operation == 5:
        print(" thankyou exiting ")
        break

    else:
        print("invalid input")
         




