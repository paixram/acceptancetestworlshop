
class Task:
    def __init__(self, description):
        self.description = description
        self.completed = False

    def __str__(self):
        status = "✓" if self.completed else "✗"
        return f"[{status}] {self.description}"


class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, description):
        self.tasks.append(Task(description))
        print("Tarea agregada.")

    def list_tasks(self):
        if not self.tasks:
            print("No hay tareas en la lista.")
        else:
            for i, task in enumerate(self.tasks):
                print(f"{i + 1}. {task}")

    def mark_completed(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].completed = True
            print("Tarea marcada como completada.")
        else:
            print("Índice inválido.")

    def clear_tasks(self):
        self.tasks.clear()
        print("Lista de tareas borrada.")

    def edit_task(self, index, new_description):
        if 0 <= index < len(self.tasks):
            self.tasks[index].description = new_description
            print("Tarea editada correctamente.")
        else:
            print("Índice inválido.")

    def list_completed(self):
        completed = [task for task in self.tasks if task.completed]
        if not completed:
            print("No hay tareas completadas.")
        else:
            print("Tareas completadas:")
            for task in completed:
                print(f"- {task}")


def menu():
    todo = TodoList()
    while True:
        print("\n--- GESTOR DE TAREAS ---")
        print("1. Agregar tarea")
        print("2. Listar tareas")
        print("3. Marcar tarea como completada")
        print("4. Borrar toda la lista")
        print("5. Editar tarea")
        print("6. Mostrar tareas completadas")
        print("0. Salir")
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            desc = input("Descripción de la tarea: ")
            todo.add_task(desc)
        elif opcion == "2":
            todo.list_tasks()
        elif opcion == "3":
            todo.list_tasks()
            try:
                idx = int(input("Número de la tarea a marcar: ")) - 1
                todo.mark_completed(idx)
            except ValueError:
                print("Entrada inválida.")
        elif opcion == "4":
            todo.clear_tasks()
        elif opcion == "5":
            todo.list_tasks()
            try:
                idx = int(input("Número de la tarea a editar: ")) - 1
                new_desc = input("Nueva descripción: ")
                todo.edit_task(idx, new_desc)
            except ValueError:
                print("Entrada inválida.")
        elif opcion == "6":
            todo.list_completed()
        elif opcion == "0":
            print("Saliendo...")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")


if __name__ == "__main__":
    menu()