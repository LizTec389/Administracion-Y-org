import tkinter as tk
from tkinter import messagebox
import json
import os

# ===============================
# FUNCIONES DE ARCHIVOS
# ===============================

# ----- SECUENCIAL -----
def guardar_secuencial():
    with open("secuencial.txt", "a", encoding="utf-8") as f:
        f.write(f"{id_var.get()},{nombre_var.get()},{carrera_var.get()}\n")
    messagebox.showinfo("Éxito", "Registro guardado (Archivo Secuencial)")

def mostrar_secuencial():
    texto.delete(1.0, tk.END)
    if os.path.exists("secuencial.txt"):
        with open("secuencial.txt", "r", encoding="utf-8") as f:
            texto.insert(tk.END, f.read())
    else:
        texto.insert(tk.END, "No hay registros")

# ----- INDEXADO -----
def guardar_indexado():
    datos = []
    if os.path.exists("indexado.json"):
        with open("indexado.json", "r", encoding="utf-8") as f:
            datos = json.load(f)

    datos.append({
        "id": id_var.get(),
        "nombre": nombre_var.get(),
        "carrera": carrera_var.get()
    })

    with open("indexado.json", "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4)

    messagebox.showinfo("Éxito", "Registro guardado (Archivo Indexado)")

def buscar_indexado():
    texto.delete(1.0, tk.END)
    if not os.path.exists("indexado.json"):
        texto.insert(tk.END, "No hay registros")
        return

    with open("indexado.json", "r", encoding="utf-8") as f:
        datos = json.load(f)

    for d in datos:
        if d["id"] == id_var.get():
            texto.insert(tk.END, f"{d}")
            return

    texto.insert(tk.END, "Registro no encontrado")

# ----- ACCESO DIRECTO -----
def guardar_directo():
    registros = []
    if os.path.exists("directo.json"):
        with open("directo.json", "r", encoding="utf-8") as f:
            registros = json.load(f)

    pos = int(posicion_var.get())

    while len(registros) <= pos:
        registros.append(None)

    registros[pos] = {
        "id": id_var.get(),
        "nombre": nombre_var.get(),
        "carrera": carrera_var.get()
    }

    with open("directo.json", "w", encoding="utf-8") as f:
        json.dump(registros, f, indent=4)

    messagebox.showinfo("Éxito", "Registro guardado (Acceso Directo)")

def leer_directo():
    texto.delete(1.0, tk.END)
    if not os.path.exists("directo.json"):
        texto.insert(tk.END, "No hay registros")
        return

    with open("directo.json", "r", encoding="utf-8") as f:
        registros = json.load(f)

    pos = int(posicion_var.get())
    if pos < len(registros) and registros[pos]:
        texto.insert(tk.END, registros[pos])
    else:
        texto.insert(tk.END, "No existe registro en esa posición")

# ===============================
# INTERFAZ GRÁFICA
# ===============================

ventana = tk.Tk()
ventana.title("Gestión de Archivos - Organizaciones de Archivo")
ventana.geometry("650x500")

# Variables
id_var = tk.StringVar()
nombre_var = tk.StringVar()
carrera_var = tk.StringVar()
posicion_var = tk.StringVar()

# Formulario
tk.Label(ventana, text="ID").grid(row=0, column=0)
tk.Entry(ventana, textvariable=id_var).grid(row=0, column=1)

tk.Label(ventana, text="Nombre").grid(row=1, column=0)
tk.Entry(ventana, textvariable=nombre_var).grid(row=1, column=1)

tk.Label(ventana, text="Carrera").grid(row=2, column=0)
tk.Entry(ventana, textvariable=carrera_var).grid(row=2, column=1)

tk.Label(ventana, text="Posición (Acceso Directo)").grid(row=3, column=0)
tk.Entry(ventana, textvariable=posicion_var).grid(row=3, column=1)

# Botones
tk.Button(ventana, text="Guardar Secuencial", command=guardar_secuencial).grid(row=4, column=0)
tk.Button(ventana, text="Mostrar Secuencial", command=mostrar_secuencial).grid(row=4, column=1)

tk.Button(ventana, text="Guardar Indexado", command=guardar_indexado).grid(row=5, column=0)
tk.Button(ventana, text="Buscar Indexado", command=buscar_indexado).grid(row=5, column=1)

tk.Button(ventana, text="Guardar Acceso Directo", command=guardar_directo).grid(row=6, column=0)
tk.Button(ventana, text="Leer Acceso Directo", command=leer_directo).grid(row=6, column=1)

# Área de texto
texto = tk.Text(ventana, width=70, height=15)
texto.grid(row=7, column=0, columnspan=2, pady=10)

ventana.mainloop()
