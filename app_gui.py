import tkinter as tk

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Lista de Tareas")

# Tamaño de la ventana
ventana.geometry("400x400")
# Campo de texto
entrada = tk.Entry(ventana, width=30)
entrada.pack(pady=10)

# Función para agregar datos
def agregar():
    texto = entrada.get()
    lista.insert(tk.END, texto)
    entrada.delete(0, tk.END)
    
# Lista para mostrar datos
lista = tk.Listbox(ventana, width=40)
lista.pack(pady=10)

# Botón agregar
boton_agregar = tk.Button(ventana, text="Agregar", command=agregar)
boton_agregar.pack(pady=5)

# Función limpiar
def limpiar():
    lista.delete(0, tk.END)

# Botón limpiar
boton_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
boton_limpiar.pack(pady=5)

ventana.mainloop()
