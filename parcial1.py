import tkinter as tk
from tkinter import messagebox

def agregar_producto():
    producto = producto_var.get()
    if producto != "Seleccione un producto":
        carrito_text.insert(tk.END, f"{producto}\n")
    else:
        messagebox.showwarning("Advertencia", "Selecciona un producto válido.")

def eliminar_producto():
    try:
        carrito_text.delete("end-2l", "end-1l")  
    except:
        messagebox.showinfo("Info", "No hay productos para eliminar.")

def comprar():
    productos = carrito_text.get("1.0", tk.END).strip()
    if productos:
        messagebox.showinfo("Compra realizada", "Gracias por tu compra:\n\n" + productos)
        carrito_text.delete("1.0", tk.END)
    else:
        messagebox.showwarning("Advertencia", "Tu carrito está vacío.")

def mostrar_ayuda():
    messagebox.showinfo("Ayuda", "1. Selecciona un producto del menú.\n2. Agrega al carrito.\n3. Puedes eliminarlo o comprar.")

def mostrar_acerca():
    messagebox.showinfo("Acerca de", "Tienda Virtual Electrónica\nVersión 1.0\nDesarrollado por Samuel Londoño")

ventana = tk.Tk()
ventana.title("Tienda Virtual Electrónica")
ventana.geometry("600x400")
ventana.config(bg="#F0F0F0")
ventana.iconbitmap("logo.ico")

marco_titulo = tk.Frame(ventana, bg="#007ACC", pady=10)
marco_titulo.pack(fill=tk.X)

titulo = tk.Label(marco_titulo, text="🛒 Tienda de Electrónicos", font=("Helvetica", 18), fg="white", bg="#007ACC")
titulo.pack()

marco_seleccion = tk.Frame(ventana, bg="#F0F0F0", pady=10)
marco_seleccion.pack()

etiqueta_producto = tk.Label(marco_seleccion, text="Producto:", font=("Arial", 12), bg="#F0F0F0")
etiqueta_producto.grid(row=0, column=0, padx=5)

producto_var = tk.StringVar()
producto_var.set("Seleccione un producto")
productos = ["Laptop", "Smartphone", "Audífonos", "Smartwatch", "Teclado", "Mouse"]
menu_producto = tk.OptionMenu(marco_seleccion, producto_var, *productos)
menu_producto.config(bg="#E0E0E0")
menu_producto.grid(row=0, column=1, padx=5)


boton_agregar = tk.Button(marco_seleccion, text="Agregar al carrito", command=agregar_producto, bg="#4CAF50", fg="white", width=18)
boton_agregar.grid(row=0, column=2, padx=5)

boton_eliminar = tk.Button(marco_seleccion, text="Eliminar del carrito", command=eliminar_producto, bg="#F44336", fg="white", width=18)
boton_eliminar.grid(row=0, column=3, padx=5)

boton_comprar = tk.Button(marco_seleccion, text="Comprar", command=comprar, bg="#2196F3", fg="white", width=10)
boton_comprar.grid(row=0, column=4, padx=5)

marco_carrito = tk.Frame(ventana, bg="#F9F9F9", padx=10, pady=10)
marco_carrito.pack(pady=10, fill=tk.BOTH, expand=True)

etiqueta_carrito = tk.Label(marco_carrito, text="Carrito de Compras:", font=("Arial", 12), bg="#F9F9F9")
etiqueta_carrito.pack(anchor="w")

carrito_text = tk.Text(marco_carrito, height=10, width=70, bg="#FFFFFF", fg="black")
carrito_text.pack()

marco_inferior = tk.Frame(ventana, bg="#F0F0F0", pady=10)
marco_inferior.pack()

boton_ayuda = tk.Button(marco_inferior, text="Ayuda", command=mostrar_ayuda, bg="#FFC107", width=10)
boton_ayuda.pack(side=tk.LEFT, padx=10)

boton_acerca = tk.Button(marco_inferior, text="Acerca de", command=mostrar_acerca, bg="#9C27B0", fg="white", width=10)
boton_acerca.pack(side=tk.LEFT, padx=10)

ventana.mainloop()
