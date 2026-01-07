from perfume import Perfume

class GestorInventario:
    from perfume import Perfume

class GestorInventario:
    def __init__(self):
        # Esta lista guardará todos nuestros objetos Perfume
        self.perfumes = []
        # Llamamos a este método para que la tienda no empiece vacía
        self.cargar_datos_iniciales()

    def cargar_datos_iniciales(self):
        # Aquí creamos los objetos y los guardamos en la lista
        p1 = Perfume("Sauvage", "Dior", "Cítrico y Amaderado", 120, 10)
        p2 = Perfume("Light Blue", "Dolce & Gabbana", "Cítrico y Floral", 80, 15)
        p3 = Perfume("Tobacco Vanille", "Tom Ford", "Dulce y Especiado", 250, 5)
        
        self.perfumes.append(p1)
        self.perfumes.append(p2)
        self.perfumes.append(p3)

    def mostrar_todo(self):
        print("\n--- Catálogo de Perfumes ---")
        for p in self.perfumes:
            print(p)