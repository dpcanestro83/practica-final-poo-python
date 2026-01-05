# La clase padre o superclase (base). Define los atributos y comportamientos generales que cualquier mascota tendría.


class Mascota:
    # Constructor: Se ejecuta al crear un objeto (instancia) de esta clase.
    def __init__(self, nombre, edad, salud, precio):
        self.nombre = nombre
        self.edad = edad
        self.salud = salud
        self.precio = precio

    # Método para modificar los datos sin tener que crear el objeto de nuevo.
    def actualizar_informacion(self, edad=None, salud=None, precio=None):
        # Los parámetros tienen "=None" por defecto para que sean opcionales.
        if edad:
            self.edad = edad  # Si se pasa una edad, se actualiza.
        if salud:
            self.salud = salud
        if precio:
            self.precio = precio

    # Método para obtener un resumen de la mascota.
    def mostrar_informacion(self):
        # Retorna una cadena de texto (f-string) formateada con los datos.
        return f"Mascota: {self.nombre}, Edad: {self.edad}, Salud: {self.salud}, Precio: {self.precio}"


# Clase hija: esta clase hereda de Mascota (indicado por Perro(Mascota)), lo que significa que ya posee nombre, edad, salud y precio.


class Perro(Mascota):
    # Constructor específico para Perro.
    def __init__(self, nombre, edad, salud, precio, raza, nivel_de_energia):
        # super() llama al constructor de la clase padre (Mascota).
        # Esto evita repetir código para asignar nombre, edad, etc.
        super().__init__(nombre, edad, salud, precio)
        # Atributos únicos que solo tienen los perros en este programa:
        self.raza = raza
        self.nivel_de_energia = nivel_de_energia

    # Método específico para mostrar los detalles propios de un perro.
    def mostrar_caracteristicas(self):
        return f"Raza: {self.raza}, Nivel de energía: {self.nivel_de_energia}"


class Gato(Mascota):
    def __init__(self, nombre, edad, salud, precio, raza, independencia):
        super().__init__(nombre, edad, salud, precio)
        self.raza = raza
        self.independencia = independencia

    def mostrar_caracteristicas(self):
        return f"Raza: {self.raza}, Independencia: {self.independencia}"
