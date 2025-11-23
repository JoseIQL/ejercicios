# empleados_tk.py
# Requiere Python 3.7+ (usa dataclasses)
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from dataclasses import dataclass, asdict
import json


# 📌 Clase que representa un empleado
@dataclass
class Empleado:
    emp_id: str
    nombre: str
    rol: str
    sueldo: float

    def a_diccionario(self):
        return asdict(self)

    @staticmethod
    def desde_diccionario(d):
        # Asegurarse de convertir sueldo a float
        return Empleado(
            emp_id=str(d.get("emp_id", "")),
            nombre=d.get("nombre", d.get("name", "")),
            rol=d.get("rol", d.get("role", "")),
            sueldo=float(d.get("sueldo", d.get("salary", 0)))
        )


# 📌 Clase que gestiona la lista de empleados
class GestorEmpleados:
    def __init__(self):
        self.empleados: list[Empleado] = []

    def agregar(self, emp: Empleado):
        self.empleados.append(emp)

    def actualizar(self, indice: int, emp: Empleado):
        if 0 <= indice < len(self.empleados):
            self.empleados[indice] = emp

    def eliminar(self, indice: int):
        if 0 <= indice < len(self.empleados):
            self.empleados.pop(indice)

    def a_json(self):
        return json.dumps([e.a_diccionario() for e in self.empleados],
                          indent=2, ensure_ascii=False)

    def guardar_archivo(self, ruta):
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(self.a_json())

    def cargar_archivo(self, ruta):
        with open(ruta, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.empleados = [Empleado.desde_diccionario(d) for d in data]


# 📌 Interfaz gráfica con Tkinter
class AplicacionEmpleados(tk.Tk):
    def __init__(self, gestor: GestorEmpleados):
        super().__init__()
        self.title("Gestor de Empleados")
        self.geometry("720x420")
        self.resizable(False, False)
        self.gestor = gestor
        self.indice_seleccionado = None
        self._crear_widgets()
        self._organizar_widgets()
        self._asignar_eventos()
        self._refrescar_lista()

    def _crear_widgets(self):
        # Frames
        self.frame_izq = ttk.Frame(self, padding=10)
        self.frame_der = ttk.Frame(self, padding=10)

        # Entradas
        self.lbl_id = ttk.Label(self.frame_izq, text="ID:")
        self.entry_id = ttk.Entry(self.frame_izq)
        self.lbl_nombre = ttk.Label(self.frame_izq, text="Nombre:")
        self.entry_nombre = ttk.Entry(self.frame_izq)
        self.lbl_rol = ttk.Label(self.frame_izq, text="Rol:")
        self.entry_rol = ttk.Entry(self.frame_izq)
        self.lbl_sueldo = ttk.Label(self.frame_izq, text="Sueldo:")
        self.entry_sueldo = ttk.Entry(self.frame_izq)

        # Botones
        self.btn_agregar = ttk.Button(self.frame_izq, text="Agregar", command=self.agregar_empleado)
        self.btn_actualizar = ttk.Button(self.frame_izq, text="Actualizar", command=self.actualizar_empleado)
        self.btn_eliminar = ttk.Button(self.frame_izq, text="Eliminar", command=self.eliminar_empleado)
        self.btn_limpiar = ttk.Button(self.frame_izq, text="Limpiar campos", command=self.limpiar_campos)

        # Lista de empleados
        self.lbl_lista = ttk.Label(self.frame_der, text="Empleados:")
        self.listbox = tk.Listbox(self.frame_der, height=18, width=45)
        self.scrollbar = ttk.Scrollbar(self.frame_der, orient="vertical", command=self.listbox.yview)
        self.listbox.config(yscrollcommand=self.scrollbar.set)

        # Área de detalle
        self.txt_detalle = tk.Text(self.frame_der, height=6, width=45, state="disabled", wrap="word")

    def _organizar_widgets(self):
        self.frame_izq.pack(side="left", fill="y")
        self.frame_der.pack(side="right", expand=True, fill="both")

        # Columna izquierda
        self.lbl_id.pack(anchor="w")
        self.entry_id.pack(fill="x")
        self.lbl_nombre.pack(anchor="w")
        self.entry_nombre.pack(fill="x")
        self.lbl_rol.pack(anchor="w")
        self.entry_rol.pack(fill="x")
        self.lbl_sueldo.pack(anchor="w")
        self.entry_sueldo.pack(fill="x")

        self.btn_agregar.pack(pady=5, fill="x")
        self.btn_actualizar.pack(pady=5, fill="x")
        self.btn_eliminar.pack(pady=5, fill="x")
        self.btn_limpiar.pack(pady=5, fill="x")
      
        # Columna derecha
        self.lbl_lista.pack(anchor="w")
        self.listbox.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.txt_detalle.pack(pady=10)

    def _asignar_eventos(self):
        self.listbox.bind("<<ListboxSelect>>", self._on_select)

    def _refrescar_lista(self):
        self.listbox.delete(0, tk.END)
        for emp in self.gestor.empleados:
            self.listbox.insert(tk.END, f"{emp.emp_id} - {emp.nombre} ({emp.rol})")

    def _leer_inputs_a_empleado(self):
        return Empleado(
            emp_id=self.entry_id.get().strip(),
            nombre=self.entry_nombre.get().strip(),
            rol=self.entry_rol.get().strip(),
            sueldo=float(self.entry_sueldo.get().strip() or 0)
        )

    def agregar_empleado(self):
        try:
            emp = self._leer_inputs_a_empleado()
            self.gestor.agregar(emp)
            self._refrescar_lista()
            self.limpiar_campos()
            messagebox.showinfo("Éxito", "Empleado agregado.")
        except Exception as ex:
            messagebox.showerror("Error al agregar", str(ex))

    def actualizar_empleado(self):
        if self.indice_seleccionado is None:
            messagebox.showwarning("Atención", "Seleccione un empleado para actualizar.")
            return
        try:
            emp = self._leer_inputs_a_empleado()
            self.gestor.actualizar(self.indice_seleccionado, emp)
            self._refrescar_lista()
            messagebox.showinfo("Éxito", "Empleado actualizado.")
        except Exception as ex:
            messagebox.showerror("Error al actualizar", str(ex))

    def eliminar_empleado(self):
        if self.indice_seleccionado is None:
            messagebox.showwarning("Atención", "Seleccione un empleado para eliminar.")
            return
        if not messagebox.askyesno("Confirmar", "¿Eliminar empleado seleccionado?"):
            return
        try:
            self.gestor.eliminar(self.indice_seleccionado)
            self.indice_seleccionado = None
            self._refrescar_lista()
            self.limpiar_campos()
            messagebox.showinfo("Éxito", "Empleado eliminado.")
        except Exception as ex:
            messagebox.showerror("Error al eliminar", str(ex))

    def _on_select(self, event):
        if not self.listbox.curselection():
            return
        idx = self.listbox.curselection()[0]
        self.indice_seleccionado = idx
        emp = self.gestor.empleados[idx]

        # Mostrar en campos
        self.entry_id.delete(0, tk.END)
        self.entry_id.insert(0, emp.emp_id)
        self.entry_nombre.delete(0, tk.END)
        self.entry_nombre.insert(0, emp.nombre)
        self.entry_rol.delete(0, tk.END)
        self.entry_rol.insert(0, emp.rol)
        self.entry_sueldo.delete(0, tk.END)
        self.entry_sueldo.insert(0, str(emp.sueldo))

        # Mostrar en detalle
        self.txt_detalle.config(state="normal")
        self.txt_detalle.delete("1.0", tk.END)
        self.txt_detalle.insert(tk.END, f"ID: {emp.emp_id}\nNombre: {emp.nombre}\nRol: {emp.rol}\nSueldo: {emp.sueldo}")
        self.txt_detalle.config(state="disabled")

    def limpiar_campos(self):
        self.entry_id.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_rol.delete(0, tk.END)
        self.entry_sueldo.delete(0, tk.END)
        self.indice_seleccionado = None
        self.txt_detalle.config(state="normal")
        self.txt_detalle.delete("1.0", tk.END)
        self.txt_detalle.config(state="disabled")
if __name__ == "__main__":
    gestor = GestorEmpleados()
    app = AplicacionEmpleados(gestor)
    app.mainloop()
