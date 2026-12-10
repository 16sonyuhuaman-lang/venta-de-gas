
# ==========================================
# CAPA DE MODELO
# ENTIDADES DEL SISTEMA
# ==========================================

class Producto:

    def __init__(self, idproducto, nombre, Capacidad, Precio, Stock):

        self.id_prod = idproducto
        self.nombre = nombre
        self.capacidad = Capacidad
        self.precio = Precio
        self.stock = Stock

    def to_dict(self):

        return {
            "id_prod": self.id_prod,
            "nombre": self.nombre,
            "capacidad": self.capacidad,
            "precio": self.precio,
            "stock": self.stock
        }
