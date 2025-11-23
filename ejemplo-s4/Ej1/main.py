from departamento import Departamento
from empresa import Empresa
if __name__ == "__main__":
    fiat = Empresa("Fiat")
    dv = Departamento("alumnos",Empresa =fiat)
    dv.saludar()