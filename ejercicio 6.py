import tkinter as tk

def convert_units():
    try:
        value = float(input_value.get())
        unit_from = unit_from_var.get()
        unit_to = unit_to_var.get()
        result = "Conversión no disponible"

        # Conversión simplificada
        if unit_from == "Metros" and unit_to == "Pies":
            result = f"{value * 3.28084:.2f} pies"
        elif unit_from == "Pies" and unit_to == "Metros":
            result = f"{value / 3.28084:.2f} metros"
        elif unit_from == "Kilogramos" and unit_to == "Libras":
            result = f"{value * 2.20462:.2f} libras"
        elif unit_from == "Libras" and unit_to == "Kilogramos":
            result = f"{value / 2.20462:.2f} kilogramos"

        output_result.set(result)
    except ValueError:
        output_result.set("Valor inválido")

# Crear la ventana principal
root = tk.Tk()
root.title("Conversor de Unidades")
root.geometry("300x250")

# Variables
units = ["Metros", "Pies", "Kilogramos", "Libras"]
unit_from_var = tk.StringVar(root)
unit_from_var.set(units[0])
unit_to_var = tk.StringVar(root)
unit_to_var.set(units[1])
output_result = tk.StringVar()

# Widgets
tk.Label(root, text="Valor a convertir:").pack(pady=5)
input_value = tk.Entry(root)
input_value.pack(pady=5)

tk.Label(root, text="Convertir de:").pack()
tk.OptionMenu(root, unit_from_var, *units).pack()

tk.Label(root, text="A:").pack()
tk.OptionMenu(root, unit_to_var, *units).pack()

tk.Button(root, text="Convertir", command=convert_units).pack(pady=10)

tk.Label(root, text="Resultado:").pack()
tk.Label(root, textvariable=output_result, font=("Arial", 12, "bold")).pack(pady=5)

# Iniciar la app
root.mainloop()
