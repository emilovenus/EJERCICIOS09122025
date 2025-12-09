import tkinter as tk
from dataclasses import dataclass
from abc import ABC, abstractmethod

combatientes = []


class Combatiente(ABC):
    def __init__(self):
        combatientes.append(self)

    @abstractmethod
    def atacar(self):
        pass


class Personaje(Combatiente):
    def __init__(self, nombre, ataque):
        super().__init__()
        self.nombre = nombre
        self.ataque = ataque

    def ejecutar_ataque(self):
        return f"{self.nombre} usa su ataque: {self.ataque}!"

    def atacar(self):
        return self.ejecutar_ataque()


@dataclass
class Equipo:
    def atacar(self):
        if not combatientes:
            return "⚠️ No hay personajes disponibles."
        
        salida = "🔥 El equipo entra en combate!\n\n"
        for combatiente in combatientes:
            salida += combatiente.atacar() + "\n"
        return salida

    def mostrar(self):
        if not combatientes:
            return "⚠️ No hay personajes creados."

        salida = "📜 Personajes actuales:\n\n"
        for combatiente in combatientes:
            salida += f"- {combatiente.nombre}\n"
        return salida
    
    def eliminar(self, eliminado):
        for combatiente in combatientes:
            if combatiente.nombre == eliminado:
                combatientes.remove(combatiente)
                return True
        return False


# Crear equipo global
equipo = Equipo()

# Insertar personajes iniciales
Personaje("emi", "bola de fuego")
Personaje("bryantt", "Super salto")


# ---------------- INTERFAZ TKINTER ----------------

ventana = tk.Tk()
ventana.title("Combatientes")
ventana.geometry("500x500")

tk.Label(ventana, text="Escribe tu nombre:").pack()
nombre = tk.Entry(ventana)
nombre.pack()

tk.Label(ventana, text="Utiliza el ataque:").pack()
ataque = tk.Entry(ventana)
ataque.pack()


def crear():
    Personaje(nombre.get(), ataque.get())
    etiqueta.config(text=f"✨ Creaste a {nombre.get()}!")


def mostrar():
    etiqueta.config(text=equipo.mostrar())


def atacar_equipo():
    etiqueta.config(text=equipo.atacar())


def eliminar():
    if equipo.eliminar(nombre.get()):
        etiqueta.config(text=f"🗑️ Eliminaste a {nombre.get()}")
    else:
        etiqueta.config(text="⚠️ No existe ese personaje.")


tk.Button(ventana, text="Crear Personaje", command=crear).pack()
tk.Button(ventana, text="Eliminar Personaje", command=eliminar).pack()
tk.Button(ventana, text="Mostrar Personajes", command=mostrar).pack()
tk.Button(ventana, text="Ataque del Equipo", command=atacar_equipo).pack()


etiqueta = tk.Label(
    ventana,
    text="Bienvenido",
    bg="black",
    fg="lime",
    font=("Consolas", 12),
    relief="sunken",
    borderwidth=2,
    width=50,
    anchor="w",
    justify="left",
)
etiqueta.pack(pady=10, padx=10)

ventana.mainloop()
