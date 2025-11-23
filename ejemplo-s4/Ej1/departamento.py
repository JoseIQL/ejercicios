from empresa import Empresa

class Departamento:

    def __init__(self,nombre, Empresa):
        self.nombre = nombre 
        self.Empresa = Empresa
        self.sectores = [
            [["Sector 1"],["Sector 2"]]
            ,[["Sector 3"],["Sector 4"]]
            ]
    def saludar(self):
        print(f"El departamento {self.nombre} de la empresa {self.Empresa.nombre} sectores : {self.sectores[0][1]}")
