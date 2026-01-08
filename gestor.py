from perfume import Perfume

class GestorInventario:
    def __init__(self):
        # Esta es nuestra "Base de Datos" inicial
        self.perfumes = [
            Perfume("Sauvage", "Dior", "Amaderado", 120, 10),
            Perfume("Light Blue", "Dolce & Gabbana", "Cítrico", 85, 15),
            Perfume("Acqua di Gio", "Giorgio Armani", "Acuático", 110, 8),
            Perfume("Black Opium", "YSL", "Floral Oriental", 95, 12)
        ]

    def mostrar_todo(self):
        print("\n--- INVENTARIO COMPLETO ---")
        for p in self.perfumes:
            print(p)

    def buscar_por_aroma(self, busqueda):
        print(f"\n--- Resultados para el aroma: '{busqueda}' ---")
        encontrado = False
        for p in self.perfumes:
            busqueda_limpia = busqueda.lower().replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u")
            aroma_perfume = p.aroma.lower().replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u")
            # Comparamos convirtiendo todo a minúsculas para evitar errores
            if busqueda_limpia in aroma_perfume:
                print(p)
                encontrado = True
        
        if not encontrado:
            print("Lo sentimos, no tenemos perfumes con ese aroma actualmente.")

    def buscar_por_presupuesto(self, maximo):
        print(f"\n--- Perfumes hasta ${maximo} ---")
        encontrado = False
        try:
            limite = float(maximo)
            for p in self.perfumes:
                if p.precio <= limite:
                    print(p)
                    encontrado = True
            
            if not encontrado:
                print("No hay perfumes que se ajusten a ese presupuesto.")
        except ValueError:
            print("Error: Por favor ingrese un número válido para el presupuesto.")