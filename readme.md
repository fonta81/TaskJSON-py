# Gestor de Tareas Pendientes (To-Do List)

Este es un script sencillo de consola escrito en Python que permite gestionar una lista de tareas pendientes y completadas. El programa incluye funcionalidades para agregar, eliminar, marcar y desmarcar tareas, así como persistencia de datos mediante el uso de un archivo en formato JSON.

## Características

* **Agregar tareas**: Permite añadir nuevos pendientes a la lista.
* **Eliminar tareas**: Elimina por completo una tarea, ya sea que esté pendiente o completada.
* **Completar tareas**: Mueve una tarea de la lista de pendientes a la lista de completados.
* **Desmarcar tareas**: Regresa una tarea completada de vuelta a la lista de pendientes.
* **Mostrar todas las tareas**: Imprime visualmente de forma organizada las tareas pendientes y completadas.
* **Persistencia de datos**: Guarda y carga el estado de tus listas en un archivo local llamado `Penidentes.json`.

## Requisitos

* Python 3.x

## Uso

1. Ejecuta el script desde tu terminal:
   ```bash
   python ListaPendientes.py