from gestor import GestorInventario
import os

def mostrar_bienvenida():
    print("="*35)
    print("   SISTEMA DE PERFUMERÍA VIRTUAL   ")
    print("="*35)
    print("Bienvenido/a a su gestor inteligente.")

def menu():
    # Instanciamos el gestor (esto crea la lista de perfumes)
    tienda = GestorInventario()
    
    while True:
        mostrar_bienvenida()
        print("\n1. Ver catálogo completo")
        print("2. Buscar por aroma (Vendedor Virtual)")
        print("3. Salir")
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            tienda.mostrar_todo()
            input("\nPresione Enter para volver al menú...")
            
        elif opcion == "2":
            aroma = input("¿Qué tipo de aroma busca? (ej: Cítrico): ")
            # Aquí llamaremos al método de búsqueda que te comenté
            tienda.buscar_por_aroma(aroma)
            input("\nPresione Enter para volver al menú...")
            
        elif opcion == "3":
            print("Gracias por usar el sistema. ¡Hasta luego!")
            break
            
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    menu()