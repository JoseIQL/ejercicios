# persona.py

class Persona:
    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.__edad = edad
    def getNombre(self):
        return self.__nombre
    def gedEdad(self):
        return self.__edad
    def saludar(self):
        print(f"Hola, mi nombre es {self.__nombre} y tengo {self.__edad} años.")
