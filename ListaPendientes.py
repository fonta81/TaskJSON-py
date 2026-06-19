#para guardar
import json
#listas de pendientes y completados
Pendientes = []
Completados = []
Todo = {
    'Pendientes':Pendientes,
    'Completados':Completados
}



def NuevoPendiente():
    NewPendiente = input('Nombre del nuevo pendiente: ')
    Pendientes.append(NewPendiente)

def EliminarPendiente():
    print('Los pendientes actuales son: ') 
    for x in Pendientes:
        print(x)
    PendienteEliminar = input('Que tarea desea eliminar?: ')
    Pendientes.remove(PendienteEliminar)

def CompletarPendiente():
    print('Los pendientes actuales son: ') 
    for x in Pendientes:
        print(x)
    Completado = input('Que pendiente quiere dar por completado?: ')
    Pendientes.remove(Completado) # se elimina de los pendientes
    Completados.append(Completado) # y se agrega a los completados

def QuitarDeCompletados():
    print('Los completados son: ')
    for x in Completados:
        print(x)
    Quitar = input('Que completado desdea desmarcar?: ')
    Completados.remove(Quitar)
    Pendientes.append(Quitar)

def MostrarTodos():
    print('='*60)
    print('PENDIENTES:')
    print('='*60)
    for x in Pendientes: print(x)
    print('='*60)
    print('COMPLETADOS:')
    print('='*60)
    for x in Completados: print(x)

def Guardar():
    global Todo
    try:
        with open('Penidentes.json', 'w', encoding='utf-8') as archivo:
            json.dump(Todo, archivo, indent=4, ensure_ascii=False)
        print('Se guardo correctamente')
    except: print('No se pudo guardar Correctamente')

def Cargar():
    global Pendientes, completados
    try:
        with open("Penidentes.json", "r", encoding="utf-8") as archivo:    
            Todo = json.load(archivo)
        Pendientes = Todo.get(Pendientes)
        Completados = Todo.get(Completados)
    except: print('No se pudo Cargar los datos correctamente')

def GuarOCarg():
    GuardaroCargar 
    

def main():
    print('='*60)
    print('1.Agregar pendiente')
    print('2.Eliminar pendiente')
    print('3.Marcar como completado')
    print('4.Desmarcar como completado')
    print('5.Mostrar todos')
    print('6.Guardar o cargar')
    print('7.Salir')
    while True:
        try:elg = int(input('Elige: '));break
        except: print('ingrese un valor numerico valido')
    
    if elg in (range(1,8)):
        if elg == 1:

        elif elg == 2:

        elif elg == 3:

        elif elg == 4:

        elif elg == 4:

        elif elg == 4:

        else: 
    else: print('ingrese un valor valido ')
        