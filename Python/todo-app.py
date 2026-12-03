#Que deberia hacer la app?
#1. Guardar listado de tareas (input y escribir listado)
#2. Mostrar listado de tareas
#3. Marcar tareas como completadas
#4. Borrar tareas

tasks = []
newTask = ""
close = False
while True:
    newTask = input("Define a new task or write 'CLOSE' to exit: ")
    if newTask == "CLOSE":
        close = True
    else:
        tasks.append(newTask)
        print(tasks)
