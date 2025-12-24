def task():
    tasks=[]# empty list enter task here
    print("---- WELCOME TO THE TASK MANAGEMENT APP----")
    total_task=int(input("enter how many task you enter : "))
    for i in range(1,total_task+1):
        task_name=input(f"Enter task {i} = ")
        tasks.append(task_name)
    print(f"Todays tasks  are \n {tasks}")
    while True:
        operation= int(input("Enter 1-Add\n 2-Update\n3-Deleted\n4-View\n n5-Exist/Stop/"))
        if operation==1:
            add=input("Enter task you want to add : ")
            tasks.append(add)
            print(f"Task {add}  has been successfully added ")
        elif operation==2:
            update_val=input("Enter task you want to update : ")
            if update_val in tasks:
                up=input("enter new task : ")
                ind=tasks.index(update_val)
                tasks[ind]=up
                print(f"update task {up}")
        elif operation==3:
            del_val=input("which task you want to delete = ")
            if del_val in tasks:
                ind=tasks.index(del_val)
                del tasks[ind]
                print(f" Task {del_val} has been deleted ......")
        elif operation==4:
            print(f"total task ={tasks}")
        elif operation==5:
            print("Closing The Programme......")
            break
        else:
            print("Invalid Input")
task()
        