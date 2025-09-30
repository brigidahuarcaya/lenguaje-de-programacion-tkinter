import tkinter as tk
from tkinter import filedialog, messagebox

def open_file():
    filepath = filedialog.askopenfilename(
        title="Abrir archivo",
        filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
    )
    if filepath:
        try:
            with open(filepath, "r", encoding="utf-8") as file:
                content = file.read()
                text_area.delete("1.0", tk.END)
                text_area.insert(tk.END, content)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")

def save_file():
    filepath = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
        title="Guardar archivo como"
    )
    if filepath:
        try:
            content = text_area.get("1.0", tk.END)
            with open(filepath, "w", encoding="utf-8") as file:
                file.write(content.rstrip())  # Elimina línea extra al final
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")

# Crear ventana principal
root = tk.Tk()
root.title("Editor de Texto Simple")
root.geometry("800x600")  # Tamaño inicial de la ventana

# Área de texto con scroll
text_area = tk.Text(root, wrap="word", undo=True)
scrollbar = tk.Scrollbar(root, command=text_area.yview)
text_area.config(yscrollcommand=scrollbar.set)

text_area.pack(side="left", expand=True, fill="both")
scrollbar.pack(side="right", fill="y")

# Barra de menú
menubar = tk.Menu(root)
file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="Abrir", command=open_file)
file_menu.add_command(label="Guardar", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Salir", command=root.quit)

menubar.add_cascade(label="Archivo", menu=file_menu)
root.config(menu=menubar)

# Ejecutar la aplicación
root.mainloop()
