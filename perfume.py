class Perfume:
    def __init__(self, nombre, marca, aroma, precio, stock):
        self.nombre = nombre
        self.marca = marca
        self.aroma = aroma  # Ejemplo: "Cítrico", "Amaderado"
        self.precio = precio
        self.stock = stock

    def __str__(self):
        # Esto sirve para que al imprimir el objeto se vea info útil
        return f"{self.nombre} ({self.marca}) - ${self.precio} | Aroma: {self.aroma} | Stock: {self.stock}"