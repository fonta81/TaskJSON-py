import json

# se crea el dicc donde se guardaran los pendientes
PendientesDicc = {}
# los pendientes con el valor 0 == incompleto // 1 == completo


class ListaPendientesClass:
    def AgregarPen(self, pendiente):  # agregar un pendiente
        PendientesDicc[pendiente] = 0  # crea uno incompleto
        print("El pendiente se agrego correctamente")

    def ElimnarPen(self, pendiente):  # eliminar pendientes
        if pendiente in PendientesDicc:  # esta en el dicc
            del PendientesDicc[pendiente]  # borra
            print("El pendiente se elimino correctamente")
        else:  # no esta:
            print("No hay tal pendiente en la lista")

    def CambiarPen(self, pendiente):  # pasar de 0 -> 1
        Estado = PendientesDicc.get(pendiente)  # guarda el estado actual
        if Estado == 1:  # si esta completo entonces para cambiar a incompleta
            Eleccion = input("Quieres cambiarlo a incompleta?\n1.si 2.no\nElige:")
            if Eleccion == "1":  # si lo quiere cambiar:
                PendientesDicc[pendiente] = 0  # cambio de valor
                print("El cambio se realizo correctamente")
            else:  # si no lo quiere cambiar:
                return
        elif Estado == 0:  # si esta incompleto para cambiar a Completada
            Eleccion = input("Quieres cambiarlo a Completada?\n1.si 2.no\nElige:")
            if Eleccion == "1":  # si lo quiere cambiar:
                PendientesDicc[pendiente] = 1  # cambia a completa
                print("El cambio se realizo correctamente")
            else:  # si no lo quiere cambiar:
                return

    def MostrarPen(self):  # mostrar los actuales:
        print("Los pendientes actuales son los siguientes:")
        for nombre_pendiente, estado in PendientesDicc.items():
            if estado == 0:  # los incompletos
                print(f"{nombre_pendiente} -> incompleto")
            elif estado == 1:  # los completos
                print(f"{nombre_pendiente} -> Completo")


class ModificarArchivo:  # guardar y cargar json
    def cargar(self):  # cargar json
        global PendientesDicc  # usar dicc
        try:
            # abre el archivo en lectura y carga los datos en el dicc principal:
            with open("PendientesClass.json", "r", encoding="utf-8") as archivo:
                PendientesDicc = json.load(archivo)
                print("Se cargaron correctamente los datos")

        except Exception as e:  # en caso de error:
            print(f"no se pudo cargar correctamente\n error: {e}")

    def Guardar(self):  # guardar
        global PendientesDicc  # usa dicc global
        try:
            # abre el arhcivo en modo escribir y guarda el dicc en el json
            with open("PendientesClass.json", "w", encoding="utf-8") as archivo:
                json.dump(PendientesDicc, archivo, indent=4, ensure_ascii=False)
                print("Guardo correctamente")
        except Exception as e:  # en caso de error:
            print(f"no se pudo guardar correctamente\n error: {e}")

    def Eleccion(self):  # eleccion del usuario:
        EleccionGuar_Carg = input("1.Guardar\n2.cargar\nElige:")
        if EleccionGuar_Carg == "2":  # cargar
            self.cargar()
        elif EleccionGuar_Carg == "1":  # guardar
            self.Guardar()
        else:  # en caso de error:
            print("Digite un valor valido")


def main():  # main
    # asigna variables a class:
    Modi = ModificarArchivo()
    pendi = ListaPendientesClass()

    while True:  # menu:
        print("\n\n")
        print("=" * 60)
        print("1.Agregar pendiente")
        print("2.Eliminar pendiente")
        print("3.Cambiar estado de pendiente")
        print("4.Mostrar pendientes actuales")
        print("5.Guardar o Cargar?")
        print("6.Salir ")
        Elige = input("Elige: ")

        if Elige == "6":
            print("Saliendo...")
            break
        elif Elige == "1":
            print("\n")  # style
            print("=" * 60)  # style
            pendi.AgregarPen(input("Ingrese el pendiente a agregar: "))
        elif Elige == "2":
            print("\n")  # style
            print("=" * 60)  # style
            pendi.ElimnarPen(input("Ingrese el pendiente a Eliminar: "))
        elif Elige == "3":
            print("\n")  # style
            print("=" * 60)  # style
            pendi.MostrarPen()
            print("\n")  # style
            pendi.CambiarPen(input("ingrese el pendiente a cambiar: "))
        elif Elige == "4":
            print("\n")  # style
            print("=" * 60)  # style
            pendi.MostrarPen()
        elif Elige == "5":
            print("\n")  # style
            print("=" * 60)  # style
            Modi.Eleccion()
        else:
            print("ingrese un valor valido")


if __name__ == "__main__":  # inicia main
    main()
