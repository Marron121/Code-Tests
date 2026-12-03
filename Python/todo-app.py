#Que deberia hacer la app?
#4. Borrar tareas
import os

class StoredTask:
    def __init__(self, id, text, completed):
        self.id = id
        self.text = text
        self.completed = completed
    def mark_as_complete(self):
        self.completed = True

    def update_id(self):
        self.id = int(self.id)-1

    def display_task(self):
        display = str(self.id) + "-> " + self.text
        if self.completed:
            display += " -> COMPLETED"
        return display

tasks = []
new_task = ""
command = "NONE"
file_name = "tasks.txt"
print("--- TODO LIST---")
while True:
    command = input("Please, write the command you want to do (write 'HELP' for a list of commands): ")
    commands = command.split()
    match commands[0]:
        case "HELP":
            print("---LIST OF COMMANDS---\n-HELP: Displays the list of commands.\n-NEW: Write a new task.\n-COMPLETE [id]: Marks the task with 'id' as completed.\n-ERASE [id]: Deletes the task with 'id'.\n-SHOW: Display all the tasks.\n-SAVE: Save the current task list to a .txt file.\n-LOAD: Loads the list of tasks from a .txt file.\n-CLOSE: Close the program.")
        case "CLOSE":
            print("---EXITING---")
            break
        case "NEW":
            new_task = input("Please, write the new task you want to add:\n")
            tasks.append(StoredTask(len(tasks) +1, new_task, False))
            print("Task with id " + str(tasks[len(tasks)-1].id) + " added.")
        case "ERASE":
            if len(commands) == 1:
                print("Please write an id.")
                continue
            id = int(commands[1])
            if id > len(tasks) or id <= 0:
                print("Task with id " + commands[1] + " does not exist.")
            else:
                tasks.pop(id-1)
                for i in range(id, len(tasks)-1):
                    tasks[i].update_id()
                print("Task with id marked as completed.")
        case "COMPLETE":
            if len(commands) == 1:
                print("Please write an id.")
                continue
            id = int(commands[1])
            if id > len(tasks) or id <= 0:
                print("Task with id " + commands[1] + " does not exist.")
            else:
                tasks[id-1].mark_as_complete()
                print("Task with id marked as completed.")
        case "SHOW":
            if len(tasks) == 0:
                print("EMPTY TASK LIST.")
                continue
            print("--CURRENT TASKS--")
            for t in tasks:
                print(t.display_task())
            print("-END OF LIST-")
        case "SAVE":
            if len(tasks) == 0:
                print("There are no tasks to save.")
                continue
            string_of_tasks = "--CURRENT TASKS--\n"
            for t in tasks:
                string_of_tasks += t.display_task() + "\n"
            string_of_tasks += "-END OF LIST-"
            file = open(file_name, "w")
            file.write(string_of_tasks)
            file.close()
            print("SAVED TASKS AT " + file_name)
        case "LOAD":
            if os.path.exists(file_name) == False:
                print("There is no file to load.")
                continue
            tasks.clear()
            file = open(file_name)
            file.readline()
            for l in file:
                current_line = l.split("->")
                if len(current_line) == 1:
                    break
                tasks.append(StoredTask(current_line[0], current_line[1].removesuffix("\n"), len(current_line) == 3))
            file.close()
            print("LOADED TASKS FROM " + file_name)
        case _:
            pass