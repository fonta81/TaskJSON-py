#para guardar
import json
#listas de pendientes y completados
Pendientes = [] # se inicia una lista vacia que guardara los pendientes
Completados = []  # se inicia una lista vacia que guardara los completados
Todo = { # se hace un dic para poder guardar y cargar mas adelante
    'Pendientes':Pendientes,
    'Completados':Completados
}
def NuevoPendiente(): # agrega un nuevo pendiente
    NewPendiente = input('Nombre del nuevo pendiente: ')
    Pendientes.append(NewPendiente)

def EliminarPendiente(): # elimina el pendiente x completo
    print('Los pendientes actuales son: ') 
    MostrarTodos()
    PendienteEliminar = input('Que tarea desea eliminar?: ')
    if PendienteEliminar in Pendientes: Pendientes.remove(PendienteEliminar) # se revisa si esta en la lista y si es asi se elimina
    elif PendienteEliminar in Completados: Completados.remove(PendienteEliminar) # se revisa si esta en la lista y si es asi se elimina
    else: print('No hay tal pendiente en la lista o escriba bien su nombre') # si no esta se muestra un mensjade de error

def CompletarPendiente(): # lo pasa a la lista de completados
    print('Los pendientes actuales son: ') 
    for x in Pendientes:
        print(x)
    Completado = input('Que pendiente quiere dar por completado?: ')
    if Completado in Pendientes:
        Pendientes.remove(Completado) # se elimina de los pendientes
        Completados.append(Completado) # y se agrega a los completados
    else: print('No hay tal pendiente en la lista o escriba bien su nombre')
def QuitarDeCompletados(): # lo regresa a la lista de pendientes
    print('Los completados son: ')
    for x in Completados:
        print(x)
    Quitar = input('Que completado desdea desmarcar?: ')
    if Quitar in Completados:
        Completados.remove(Quitar)
        Pendientes.append(Quitar)
    else: print('No hay tal pendiente en la lista o escriba bien su nombre')

def MostrarTodos(): # imprime tanto completados como pendientes
    print('-'*60)
    print('PENDIENTES:')
    print('-'*60)
    for x in Pendientes: print(x)
    print('-'*60)
    print('COMPLETADOS:')
    print('-'*60)
    for x in Completados: print(x)

def Guardar(): # lo guarda en un archivo json
    global Todo
    try:
        with open('Penidentes.json', 'w', encoding='utf-8') as archivo:
            json.dump(Todo, archivo, indent=4, ensure_ascii=False)
        print('Se guardo correctamente')
    except: print('No se pudo guardar Correctamente')

def Cargar(): # lo carga a partir del archivo json
    global Pendientes, completados
    try:
        with open("Penidentes.json", "r", encoding="utf-8") as archivo:    
            Todo = json.load(archivo)
        Pendientes = Todo.get('Pendientes')
        Completados = Todo.get('Completados')
        print('Se cargaron correctamente los datos')
    except: print('No se pudo Cargar los datos correctamente')

def GuarOCarg():
    while True: # usuario selecciona guardar o cargar
        try: GuardaroCargar = int(input('1.Guardar       2.Cargar \nElige: ')); break
        except: print('ingrese un valor valido') # int?
    
    if GuardaroCargar in range(1,3): # 1-2?
        if GuardaroCargar == 1: Guardar() # usa la funcion guardar
        else: Cargar() # usa la funcion cargar
    else: print('ingrese un valor valido')
    

def main():
    while True:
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
        
        if elg in range(1,8): #1-7?
            if elg == 1:
                print('='*60)
                NuevoPendiente()
            elif elg == 2:
                print('='*60)
                EliminarPendiente()
            elif elg == 3:
                print('='*60)
                CompletarPendiente()
            elif elg == 4:
                print('='*60)
                QuitarDeCompletados()            
            elif elg == 5:
                print('='*60)
                MostrarTodos()
            elif elg == 6:
                print('='*60)
                GuarOCarg()
            else: break
        else: print('ingrese un valor valido ')
            
main()