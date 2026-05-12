# ===== Importing external modules ===========
import os
from datetime import datetime

# TODO: Implement the following functionality


def load_users():
    users = {}
    '''loading all users'''

# check if file exists it it doesnt recreate it
         
    try:
        with open("user.txt", "r", encoding="utf-8") as file:
            for line in file:
                username, password = [
                 item.strip() for item in line.strip().split(",")
                ]
                users[username] = password
    except FileNotFoundError:
        print("Error: user.txt file not found")
    return users
 
   
users = load_users()    
# ******* login section *******
while True:
    username = input("Enter your name: ")
    password = input("Enter your password: ")
    if username in users and users[username] == password:
        print("\nLogin successfully")
        break
    else:
        print("OOPS! invalid username and password")
        print("\nplease try again")


# ********** Registering a new user **********

# defining the reg_user function


def reg_user(username, users):
    '''Only available for admin'''
    if username != "admin":
        print("Only admin can register new users.")
        return users
    while True:
        new_user = input("Enter a new username: ").strip()
        if new_user in users:
            print("User already exists.")
            continue

        new_password = input("Enter a new password: ").strip()
        confirm_password = input("Confirm your password: ").strip()

        if new_password == confirm_password and new_password:
            with open("user.txt", "a", encoding="utf-8") as file:
                file.write(f"{new_user}, {new_password}\n")

                users[new_user] = new_password
                print("New user registered.")
                break
        else:
            print("X passwords do not match") 

        return users

# ********** Adding new task **********   y


def add_task(users):
    '''Adding new tasks'''
    max_attempts = 3
    attempts = 0

    while attempts < max_attempts:
        assigned_to = input("Enter username of the person  the task is for: ")
    
        if assigned_to in users:
            break
        else:
            print("User doesnt exists. \nPlease try again!")
        attempts += 1
 
    else:
        # if the loop completes without a valid input
        print("Too many invalid attempts. Task not added")
        return
   
    title = input("Enter the title of the task: ").strip()
    description = input("Enter the description of the task: ").strip()
    
    # validate due date format(DD-MM-YYYY) as written in tasks.txt
    while True:
        due_date_input = input("Enter the due date(DD-MM-YYYY): ").strip()
        try:
            due_date = datetime.strptime(due_date_input, "%d-%m-%Y").date()
            break
        except ValueError:
            print("Invalid date format.please enter date as DD-MM-YYYY.")
    
    assigned_date = datetime.today().date()
    completed = "No"

# format dates as DD-MM-YYYY for consistency
    formatted_due_date = due_date.strftime("%d-%m-%Y") 
    formatted_assigned_date = assigned_date.strftime("%d-%m-%Y")

# save task to file
    with open("tasks.txt", "a", encoding="utf-8")as file:
        task_line = (
            f"{assigned_to}, {title}, {description},"
            f"{formatted_assigned_date}, {formatted_due_date}, {completed}\n"
                     ) 
        file.write(task_line)
        print("Task successfully loaded.")
    
    
# ********** View all tasks **********

def view_all(): 
    '''Viewing all tasks'''
    print("\n *******All Tasks ******* ")
 
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
    except FileNotFoundError:
        print("Error: tasks.txt not found.")
        return
            
    if not tasks:
        print("No tasks found.")
        return
    
    found_valid_task = False
    for index, task in enumerate(tasks, 1):
        task_line = task.strip()
       
        if not task_line:
            continue
        
        parts = [p.strip() for p in task_line.split(",")]
              
        if len(parts) != 6:
            print(
                f"Skipping malformed task line: {task.strip()} "
                f"(Expected 6 fields, got {len(parts)}) "
            )
            continue
    
        assigned_to, title, description, assigned_date, due_date, \
            completed = parts
   
        print(f"""
    ********** Task {index} *********
    Task:              {title}  
    Assigned to:       {assigned_to}
    Date Assigned:     {assigned_date}
    Due date:          {due_date}
    Task Completed:     {completed}
    Task Description:   {description}
    """)
    found_valid_task = True
    if not found_valid_task:
        print("No valid tasks found in tasks.txt")


# ******* Recursive validation function

def get_valid_task_number(user_tasks):
    '''validate task number'''
    
    prompt = f"Select a task number (1-{len(user_tasks)}), or -1 to return:"
    try:
        choice = int(input(prompt))
    except ValueError:
        print("Invalid input-please enter a number.")
        return get_valid_task_number(user_tasks)

    if choice == -1:
        # the return none indicates return to menu
        return None
    if not (1 <= choice <= len(user_tasks)):
        print("Number out of range, try again.")
        return get_valid_task_number(user_tasks)

    return choice

                   
# ********** View my tasks **********


def view_mine(username):
    '''viewing user's tasks'''
    
    print(f"\n *******Tasks for {username} *******")
    #  store user's task & their line index 
    user_tasks = []   
     
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
    except FileNotFoundError:
        print("Error: tasks.txt not found.")
        return
    # Collect all tasks assigned to the user     
    for i, task in enumerate(tasks):
        task_parts = task.strip().split(",")
        
        if len(task_parts) != 6:
            print(
                f"Skipping malformed task line: {task.strip()} "
                f"(Expected 6 fields, got {len(task_parts)}) "
                )
            continue
            
        if task_parts[0].strip() == username:
            user_tasks.append((i, task_parts))
                  
            print(f"""
    Task #{len(user_tasks)}                     
    Title:             {task_parts[1]}
    Description:       {task_parts[2]}
    Date Assigned:     {task_parts[3]}
    Due date:          {task_parts[4]}
    Task Completed:    {task_parts[5]}
    """)
    if not user_tasks:
        print("You have no tasks assigned to you.")  
        return

    # recursive input validation
    selection = get_valid_task_number(user_tasks)
    # allow user to return to main menu
    if selection is None:
        return

    # retrieve the original index of the task in the file
    task_index = user_tasks[selection - 1][0]
    selected_task_parts = user_tasks[selection - 1][1]
      
    action = input("Enter 'c' to make complete / 'e' to edit: ").lower()

    if action == 'c':
        selected_task_parts[5] = "Yes"
        print("Task marked as Complete.")
        
    elif action == 'e':
        if selected_task_parts[5].lower() == 'yes':
            print("You cannot edit a completed task.")
            return
          
    new_username = input("""Enter new username (leave blank
        to keep the same): """)
    new_due = input("""Enter new due date 
        (leave to keep the same): """).strip()
          
    if new_username:
        if new_username not in users:
            print("Invalid username. Edit cancelled.")
            return
        selected_task_parts[0] = new_username
        
        if new_due:
            try:
                # validate date
                datetime.strftime(new_due, "%d-%m-%Y")
                selected_task_parts[4] = new_due
            except ValueError:
                print("Invalid date format. Edit cancelled.")
                return
    else:
        print("Task updated.")

# rebuild the updated task, save it & overwrite it in the original list
    tasks[task_index] = ", ".join(selected_task_parts) + "\n"
    with open("tasks.txt", "w") as file:
        file.writelines(tasks)


# ******** View completed tasks *******


def view_completed():   
    if username != 'admin':
        print("Only admin can view completed tasks.")
        return
        
    print("\n *******Completed Tasks*******")
    try:    
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
    except FileNotFoundError:
        print("tasks.txt not found.")
        return 
            
    # check if any completed task exist
    found = False
            
    for i, task in enumerate(tasks):
        task_parts = [part.strip() for part in task.strip().split(",")]
        
        if len(task_parts) < 6:
            continue
             
        assigned_to, title, description, assigned_date, \
            due_date, completed = task_parts 
                  
        if completed.lower() == "yes":
            found = True
            print(f"""
        Task #{i + 1}             
        Assigned to:       {assigned_to}
        Title:              {title}
        Task Description:  {description}
        Assigned date:     {assigned_date}
        Due date:          {due_date}
        Task Completed:     {completed}
        """)
                    
    if not found:
        print("No completed tasks found.")
            
            
# ******** Delete a task *******


def delete_task():
    if username != "admin":
        print("Only admin can delete tasks.")
        return
        
    try:
        with open("tasks.txt", "r", encoding="utf-8") as file:
            tasks = file.readlines()
    except FileNotFoundError:
        print("tasks.txt not found")
        return
        
    # filtering out malformed tasks
    valid_tasks = []
    for i, task in enumerate(tasks):
        task_parts = task.strip().split(",")
                
        if len(task_parts) != 6: 
            print(f"Skipping malformed task{task.strip()}")
            continue
        
        valid_tasks.append((i, task))  # store(original_index, task_line)  
                
    if not valid_tasks:
        print("No valid task to delete.")
        return
                
    # loop until valid deletion or cancellation is done
    while True:
        print("********** All Valid Tasks **********")
        for i, (ori_index, task_line) in enumerate(valid_tasks, 1):
            task_parts = [pat.strip() for pat in task_line.strip().split(",")] 
            print(f"{i}. {task_parts[1]} (To: {task_parts[0]})")
                
        # asking admin for the task number to delete or x to cancel
        
            user_input = (input("""\nEnter the task number to delete 
                or 'x to cancel: """)).strip().lower()
            if user_input == 'x':
                print("Task deletion cancelled")
                return 
            try:
                # since now we know there is no "x". user_input as an integer
                task_num = int(user_input)
                if not (1 <= task_num <= len(valid_tasks)):
                    print("Invalid task number. please try again.")
                    continue
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue
          
            # get original index in the full task list
            ori_index = valid_tasks[task_num - 1][0]
            # delete the selected task
            tasks.pop(ori_index)
            
            # save the updated task list
            with open("tasks.txt", "w", encoding="utf-8") as file:
                file.writelines(tasks)
                
            print("Task deleted successfully.")
            return
            

# ******* Generate reports *******


def generate_reports():
    '''confirms before overwriting existing reports'''
    
    files = ("task_overview.txt", "user_overview.txt")
    if any(os.path.exists(f) for f in files):
        choice = input('''Reports already exist. 
                        Overwrite them? (y/n): ''').lower()
        if choice != 'y':
            print("Report generation cancelled.")
            return
        
    # read all tasks
    try:
        with open("tasks.txt", "r", encoding="utf-8") as file:
            tasks = [line.strip().split(",") for line in file.readlines()]
    except FileNotFoundError:
        print("Error: tasks.txt not found.")
        return
                
    total_tasks = len(tasks) 
    completed_tasks = 0
    uncompleted_tasks = 0
    overdue_tasks = 0
    today = datetime.today() 
      
    for task in tasks:
        if len(task) < 6: 
            continue
        completed = task[5].strip().lower() == 'yes'
        try:
            due_date = datetime.strptime(task[4].strip(), "%d-%m-%Y") 
        except ValueError:
            print(f"Error: invalid date format in {task}")
            continue
    
        if completed:
            completed_tasks += 1
        
        else:
            uncompleted_tasks += 1
        if due_date < today:
            overdue_tasks += 1
            
    # Avoid division by zero
    perc_incomp = (uncompleted_tasks / total_tasks) * 100 if total_tasks else 0
    percent_overdue = (overdue_tasks / total_tasks) * 100 if total_tasks else 0
    
    # write task report
    try:
        with open("task_overview.txt", "w") as file:
            file.write(f"Total tasks: {total_tasks}\n")
            file.write(f"Completed tasks: {completed_tasks}\n")
            file.write(f"Uncompleted tasks: {uncompleted_tasks}\n")
            file.write(f"Overdue tasks: {overdue_tasks}\n")
            file.write(f"Percentage incomplete: {perc_incomp:.2f}%\n")
            file.write(f"Percentage overdue: {percent_overdue:.2f}%\n")
    except Exception as e:
        print("Error writing to task_overview.txt:", e)
        
    # load user data
    try:
        with open("user.txt", "r", encoding="utf-8") as file:
            users = [line.strip().split(",")[0] for line in file.readlines()]
    except FileNotFoundError:
        print("Error: user.txt not found")
        return
    
    # write user report
    try:
        with open("user_overview.txt", "w", encoding="utf-8") as file:
            file.write(f"Total users: {len(users)}\n")
            file.write(f"Total tasks: {total_tasks}\n\n")
        
            # write table header
            file.write(f'''{'User':<12}{'Tasks':<8}{'Completed':<10}
                       {'Incomplete':<11}{'Overdue':<8}{'% of Total':<12}\n''')
            file.write("-" * 61 + "\n")
        
            for user in users:
            
                user_tasks = [task for task in tasks if task[0] == user]
                num_user_tasks = len(user_tasks)   
                completed = sum(1 for task in user_tasks if task[5].lower() == 'yes')
                uncompleted = num_user_tasks - completed
                overdue = sum(
                    1 for task in user_tasks
                    if task[5].lower() == 'no' and 
                    datetime.strptime(task[4].strip(), "%d-%m-%Y") < today
                )  
    
                percent_user_total = (num_user_tasks / total_tasks) * 100 if total_tasks else 0
            
                # write table row
                file.write(f'''{user:<12}{num_user_tasks:<8}{completed:<10}
                           {uncompleted:<11}{overdue:<8}{percent_user_total:<10.2f}%\n''')
        print("Reports successfully generated.")
    except Exception as e:
        print("Error writing to user_overview.txt:", e)
        return    
        
  
# ******* displaying statistics *******
 

def display_statistics():
    
    # if the report files don't exist, generate them first
    files = ("task_overview.txt", "user_overview.txt")
    for f in files:
        if not os.path.exists(f):
            print("Reports not found. Generating reports now...")
            generate_reports()
            break  # to avoid generating twice
     
    # display task statistics
    try:
        with open("task_overview.txt", "r") as file:
            print("\n ***** Task Overview ******")
            print(file.read())
             
    except FileNotFoundError:
        print("Error: task_overview.txt not found.")
         
    except Exception as e:
        print(f"Unexpected error reading task_overview.txt: {e}")
         
    # display user statistics
    try:
        with open("user_overview.txt", "r") as file:
            print("\n ***** User Overview *****")
            print(file.read())
            
    except FileNotFoundError:
        print("Error: user_overview.txt not found.")
         
    except Exception as e:
        print(f" Unexpected error reading user_overview.txt: {e}")
         

# ******* Main Menu *******

def display_menu():
    
    print("\n Select one of the following options: ")
    if username == "admin":
         
        print("r   - Register a user")
        print("a   - Add task")
        print("va  - View all tasks")
        print("vm  - View my tasks")
        print("vc  - View completed tasks")
        print("del - Delete tasks")
        print("ds  - Display statistics")
        print("gr  - Generate reports")
        print("e   - Exit")
      
    else:
        print("a - add task") 
        print("va - view all tasks")
        print("vm - view my tasks") 
        print("e - exit ") 
  
     
while True:
    display_menu()   
    option = input("Enter your choice: ").lower() 
    
    if option == 'r':
        reg_user(username, users)
    elif option == 'a':
        add_task(users)
    elif option == 'va':
        view_all()
    elif option == 'vm':
        view_mine(username)
    elif option == 'vc':
        username == 'admin'
        view_completed()
    elif option == 'del':  
        delete_task()  
    elif option == 'gr':  
        generate_reports()
    elif option == 'ds':
        display_statistics()
      
   
# ******** Exit Program *******
    elif option == 'e':
        print("Goodbye!")
        exit() 

    else:
        print("You have entered an invalid input. Please try again")