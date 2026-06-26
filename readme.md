# To-Do List Manager

An interactive command-line application written in Python that allows you to manage a list of tasks or pending items. It features the ability to add, delete, and modify their status (complete/incomplete), as well as persist the data locally using a JSON file.

## Features

- **Task Management**: Easily add and delete tasks using an interactive, menu-driven interface.
- **Status Control**: Toggle task statuses between *Complete* and *Incomplete*.
- **Data Persistency**: Save your tasks and load them at any time from a local JSON file (`PendientesClass.json`).

## Requirements

- **Python 3.x** installed on your system.
- No third-party libraries or external dependencies are required (it uses the native `json` module).

## Code Structure

The script is organized using Object-Oriented Programming (OOP) principles:

- `ListaPendientesClass`: Controls the internal logic of the tasks dictionary (adding, deleting, updating status, and displaying).
- `ModificarArchivo`: Manages the Input/Output (I/O) processes to save or read the JSON file.
- `main()`: Houses the main application loop and handles the interactive user menu.

## Installation and Usage

1. **Clone or download** the file containing the source code `ListaPendientes.py`.
2. Open a terminal or command prompt in the directory where the file is located.
3. Run the script using the following command:

```bash
python ListaPendientes.py
