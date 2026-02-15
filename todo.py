import os
import json
from datetime import date

file_name = "task.json"

def load_task():
  if not os.path.exists(file_name):
    return[]
  else:
    with open(file_name, "r") as f:
      return json.load(f)
    
def save_task(tasks):
  with open(file_name,"w") as f:
    return json.dump(tasks, f, indent=5)

def add_task():
  tasks = load_task()
  task_name = input("Enter a task :- ")

  task ={
    "id" : len(tasks)+1,
    "task" : task_name,
    "done" : False,
    "createdAt" : str(date.today())
  }

  tasks.append(task)
  save_task(tasks)
  print("Task added successfully ✅.")

def view_task():
  tasks = load_task()
  if not tasks:
    print("No task found ❎.")
    return
  
  for task in tasks:
    status = "✔️" if task["done"] else "❌"
    print(f'{task["id"]} {task["task"]} [{status}]')

def mark_done():
  tasks = load_task()
  task_id =int(input("Enter task id for mark done :- "))
  for task in tasks:
    if(task["id"]==task_id):
      task["done"]= True
      save_task(tasks)
      print("Task mark as done successfully ✅.")
      return
  
  print("Task not found ❎.")

def del_task():
  tasks = load_task()
  task_id =int(input("Enter task id for deleting a task :- "))
  tasks = [task for task in tasks if task["id"] != task_id]
  save_task(tasks)
  print("Task deleted successfully 🗑️")

def main():
  while True:
    print("\n--- TO-DO CLI APP ---")
    print("\n1. Add Task")
    print("\n2. View Task")
    print("\n3. Task Mark as Done")
    print("\n4. Delete Task")
    print("\n5. Exit\n")


    choice = input("Choose an option from above :- ")

    if(choice== "1"):
      add_task()
    elif(choice == "2"):
      view_task()
    elif(choice == "3"):
      mark_done()
    elif(choice == "4"):
      del_task()
    elif(choice == "5"):
      print("Thank You!")
      break
    else:
      print("Invalid choice")

if __name__ == "__main__":
  main()
    




    
