import json

PendientesDicc = {}


class ListaPendientesClass:
    def AgregarPen(self, pendiente):
        PendientesDicc[pendiente] = 0
        print("El pendiente se agrego correctamente")

    def ElimnarPen(self, pendiente):
        if pendiente in PendientesDicc:
            del PendientesDicc[pendiente]
            print("El pendiente se elimino correctamente")
        else:
            print("No hay tal pendiente en la lista")

    def CambiarPen(self, pendiente):
        Estado = PendientesDicc.get(pendiente)
        if Estado == 1:  # para cambiar a incompleta
            Eleccion = input("Quieres cambiarlo a incompleta?\n1.si 2.no\nElige:")
            if Eleccion == "1":
                PendientesDicc[pendiente] = 0
                print("El cambio se realizo correctamente")
            else:
                return
        elif Estado == 0:  # para cambiar a Completada
            Eleccion = input("Quieres cambiarlo a Completada?\n1.si 2.no\nElige:")
            if Eleccion == "1":
                PendientesDicc[pendiente] = 1
                print("El cambio se realizo correctamente")
            else:
                return

    def MostrarPen(self):
        print("Los pendientes actuales son los siguientes:")
        for pendiente, completo in PendientesDicc.items():
            if completo == 0:
                print(f"{pendiente} -> incompleto")
            elif completo == 1:
                print(f"{pendiente} -> Completo")


class ModificarArchivo:
    def cargar(self):
        global PendientesDicc
        try:
            with open("PendientesClass.json", "r", encoding="utf-8") as archivo:
                PendientesDicc = json.load(archivo)
                print("Se cargaron correctamente los datos")

        except Exception as e:
            print(f"no se pudo cargar correctamente\n error: {e}")

    def Guardar(self):
        global PendientesDicc
        try:
            with open("PendientesClass.json", "w", encoding="utf-8") as archivo:
                json.dump(PendientesDicc, archivo, indent=4, ensure_ascii=False)
                print("Guardo correctamente")
        except Exception as e:
            print(f"no se pudo guardar correctamente\n error: {e}")

    def Eleccion(self):
        GuardarCargar = input("1.Guardar\n2.cargar\nElige:")
        if GuardarCargar == "2":
            self.cargar()
        elif GuardarCargar == "1":
            self.Guardar()
        else:
            print("Digite un valor valido")


def main():
    Modi = ModificarArchivo()
    pendi = ListaPendientesClass()

    while True:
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
            print("\n")
            print("=" * 60)
            pendi.AgregarPen(input("Ingrese el pendiente a agregar: "))
        elif Elige == "2":
            print("\n")
            print("=" * 60)
            pendi.ElimnarPen(input("Ingrese el pendiente a Eliminar: "))
        elif Elige == "3":
            print("\n")
            print("=" * 60)
            pendi.MostrarPen()
            print("\n")
            pendi.CambiarPen(input("ingrese el pendiente a cambiar: "))
        elif Elige == "4":
            print("\n")
            print("=" * 60)
            pendi.MostrarPen()
        elif Elige == "5":
            print("\n")
            print("=" * 60)
            Modi.Eleccion()
        else:
            print("ingrese un valor valido")


if __name__ == "__main__":
    main()
