import json
import os

class Task:
    def __init__(self, title, description, deadline, completed=False):
        self.title = title
        self.description = description
        self.deadline = deadline
        self.completed = completed

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "deadline": self.deadline,
            "completed": self.completed
        }

class ProjectManager:
    def __init__(self, filename='tareas_blog.json'):
        self.filename = filename
        self.tasks = []
        self.load_data()

    def add_task(self, title, description, deadline):
        new_task = Task(title, description, deadline)
        self.tasks.append(new_task)
        self.save_data()
        print(f"\n✅ Tarea '{title}' guardada.")

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].completed = True
            self.save_data()
            print(f"\n✨ ¡Felicidades! Tarea '{self.tasks[index].title}' completada.")
        else:
            print("\n❌ Número de tarea no válido.")

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            self.save_data()
            print(f"\n🗑️ Tarea '{removed.title}' eliminada.")
        else:
            print("\n❌ Número de tarea no válido.")

    def save_data(self):
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump([t.to_dict() for t in self.tasks], f, indent=4, ensure_ascii=False)

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.tasks = [Task(**item) for item in data]
            except Exception:
                self.tasks = []

# --- INTERFAZ DE USUARIO ---
if __name__ == "__main__":
    manager = ProjectManager()

    while True:
        print("\n" + "="*30)
        print("📋 PANEL DE CONTROL DEL BLOG")
        print("="*30)
        print("1. Agregar nueva tarea")
        print("2. Ver lista de pendientes")
        print("3. Marcar como completada ✅")
        print("4. Eliminar tarea 🗑️")
        print("5. Salir")
        
        opcion = input("\nSelecciona una opción (1-5): ")

        if opcion == "1":
            t = input("Título: ")
            d = input("Descripción: ")
            f = input("Fecha (Ej: 25/01): ")
            manager.add_task(t, d, f)
            
        elif opcion == "2":
            if not manager.tasks:
                print("\n📭 No hay nada pendiente.")
            else:
                print("\n--- TAREAS ACTUALES ---")
                for i, task in enumerate(manager.tasks):
                    estado = "✅" if task.completed else "⏳"
                    print(f"{i+1}. {task.title} [{estado}] - {task.deadline}")
                    
        elif opcion == "3":
            if not manager.tasks:
                print("\nNo hay tareas para completar.")
                continue
            num = int(input("¿Qué número de tarea completaste?: ")) - 1
            manager.complete_task(num)

        elif opcion == "4":
            if not manager.tasks:
                print("\nNo hay tareas para eliminar.")
                continue
            num = int(input("¿Qué número de tarea quieres borrar?: ")) - 1
            manager.delete_task(num)
                    
        elif opcion == "5":
            print("¡Hasta la próxima!")
            break