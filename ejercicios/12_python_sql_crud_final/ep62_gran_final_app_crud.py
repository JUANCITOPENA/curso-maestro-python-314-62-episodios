# Tkinter viene nativo en Python (cero pip install)
import tkinter as tk
from tkinter import messagebox
from ep58_crud_consola_p1 import crear_producto

def guardar_en_sql():
    nom, pr = ent_nom.get().strip(), ent_pr.get().strip()
    if not nom or not pr:
        return messagebox.showwarning('Aviso', 'Completa ambos campos')
    crear_producto(nom, float(pr))
    lista.insert(tk.END, f'{nom} -> RD$ {float(pr):,.2f}')
    ent_nom.delete(0, tk.END); ent_pr.delete(0, tk.END)
    messagebox.showinfo('Exito', 'Guardado en SQL Server!')

root = tk.Tk(); root.title('Sistema Comercial JPV - Python 3.14')
ent_nom = tk.Entry(root, width=28); ent_nom.pack(pady=4)
ent_pr  = tk.Entry(root, width=28); ent_pr.pack(pady=4)
tk.Button(root, text='Guardar en SQL Server', command=guardar_en_sql).pack(pady=6)
lista = tk.Listbox(root, width=36, height=5); lista.pack(pady=6)
root.mainloop()
