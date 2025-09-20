import customtkinter as ctk
from tkinter import ttk


root = ctk.CTk()
root.geometry('800x400')
root.title("Northwind Management")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


notebook = ttk.Notebook(root)

tab1 = ctk.CTkFrame(notebook)
tab2 = ctk.CTkFrame(notebook)
tab3 = ctk.CTkFrame(notebook)
tab4 = ctk.CTkFrame(notebook)

notebook.add(tab1, text="FINCAS")
notebook.add(tab2, text="PARCELAS")
notebook.add(tab3, text="EMPLEADOS")
notebook.add(tab4,text="PRODUCTOS")

notebook.pack(expand=True, fill="both")

# Título
titulo = ctk.CTkLabel(tab1,text="FORMULARIO DE FINCAS",font=("algerian", 30, "bold"))
titulo.pack(pady=20)

# Frame para contener el formulario
form_frame = ctk.CTkFrame(tab1)
form_frame.pack(pady=20, anchor="w", padx=50)

ctk.CTkLabel(form_frame, text="ID_FINCA:", font=("algerian", 18)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
idfinca = ctk.CTkEntry(form_frame, width=250, font=("algerian", 18))
idfinca.grid(row=1, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="NOMBRE:", font=("algerian", 18)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
nombre = ctk.CTkEntry(form_frame, width=250, font=("algerian", 18))
nombre.grid(row=2, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="latitud:", font=("algerian", 18)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
latitud = ctk.CTkEntry(form_frame, width=250, font=("Arial", 18))
latitud.grid(row=3, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="longitud:", font=("algerian", 18)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
longitud = ctk.CTkEntry(form_frame, width=250, font=("algerian", 12))
longitud.grid(row=4, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="HECTAREAS:", font=("algerian", 18)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
extension_total_hectareas = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
extension_total_hectareas.grid(row=5, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="ALTITUD :", font=("algerian", 18)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
altitud = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
altitud.grid(row=6, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="TEMPERATURA:", font=("algerian", 18)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
temp_p_a = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
temp_p_a.grid(row=7, column=1, sticky="w", pady=10)


ctk.CTkLabel(form_frame, text="tipo_suelo:", font=("algerian", 18)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
suelo = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
suelo.grid(row=8, column=1, sticky="w", pady=10)


ctk.CTkLabel(form_frame, text="ubicacion/region:", font=("algerian", 18)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
region = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
region.grid(row=9, column=1, sticky="w", pady=10)

button_frame = ctk.CTkFrame(tab1)
button_frame.pack(pady=20)



# Botones de acción
btn_save = ctk.CTkButton(button_frame, text="Guardar", font=("Arial", 12))
btn_save.pack(side=ctk.LEFT, padx=5)

btn_update = ctk.CTkButton(button_frame, text="Actualizar", font=("Arial", 12))
btn_update.pack(side=ctk.LEFT, padx=5)

btn_delete = ctk.CTkButton(button_frame, text="Eliminar", font=("Arial", 12))
btn_delete.pack(side=ctk.LEFT, padx=5)

btn_clear = ctk.CTkButton(button_frame, text="Limpiar", font=("Arial", 12))
btn_clear.pack(side=ctk.LEFT, padx=5)




# PESTAÑA 2 (PARCELAS)

titulo = ctk.CTkLabel(tab2,text="FORMULARIO DE PARCELAS",font=("algerian", 30, "bold"))
titulo.pack(pady=20)

form_frame = ctk.CTkFrame(tab2)
form_frame.pack(pady=20, anchor="w", padx=50)

ctk.CTkLabel(form_frame, text="ID_PARCELA:", font=("algerian", 18)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
idparcela = ctk.CTkEntry(form_frame, width=250, font=("algerian", 18))
idparcela.grid(row=1, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="hectareas:", font=("algerian", 18)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
area_hectareas = ctk.CTkEntry(form_frame, width=250, font=("algerian", 18))
area_hectareas.grid(row=2, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="SISTEMA_RIEGO:", font=("algerian", 18)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
riego = ctk.CTkEntry(form_frame, width=250, font=("Arial", 18))
riego.grid(row=3, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="historial_uso:", font=("algerian", 18)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
historial = ctk.CTkEntry(form_frame, width=250, font=("algerian", 12))
historial.grid(row=4, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="ID_FINCA:", font=("algerian", 18)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
idfinca = ctk.CTkEntry(form_frame, width=250, font=("algerian", 18))
idfinca.grid(row=5, column=1, sticky="w", pady=10)


button_frame = ctk.CTkFrame(tab2)
button_frame.pack(pady=20)



# Botones de acción
btn_save = ctk.CTkButton(button_frame, text="Guardar", font=("Arial", 12))
btn_save.pack(side=ctk.LEFT, padx=5)

btn_update = ctk.CTkButton(button_frame, text="Actualizar", font=("Arial", 12))
btn_update.pack(side=ctk.LEFT, padx=5)

btn_delete = ctk.CTkButton(button_frame, text="Eliminar", font=("Arial", 12))
btn_delete.pack(side=ctk.LEFT, padx=5)

btn_clear = ctk.CTkButton(button_frame, text="Limpiar", font=("Arial", 12))
btn_clear.pack(side=ctk.LEFT, padx=5)


#PESTAÑA 3 (EMPLEADOS)

titulo = ctk.CTkLabel(tab3,text="FORMULARIO DE EMPLEADOS",font=("algerian", 30, "bold"))
titulo.pack(pady=20)

# Frame para contener el formulario
form_frame = ctk.CTkFrame(tab3)
form_frame.pack(pady=20, anchor="w", padx=50)

ctk.CTkLabel(form_frame, text="id_empleado:", font=("algerian", 18)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
idempleado = ctk.CTkEntry(form_frame, width=250, font=("algerian", 18))
idempleado.grid(row=1, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="DNI:", font=("algerian", 18)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
dni_employee = ctk.CTkEntry(form_frame, width=250, font=("algerian", 18))
dni_employee.grid(row=2, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="nombre:", font=("algerian", 18)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
nombre_employee = ctk.CTkEntry(form_frame, width=250, font=("Arial", 18))
nombre_employee.grid(row=3, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="apellido:", font=("algerian", 18)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
apellido_employee = ctk.CTkEntry(form_frame, width=250, font=("algerian", 12))
apellido_employee.grid(row=4, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="fecha_nacimiento:", font=("algerian", 18)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
fecha_employee = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
fecha_employee.grid(row=5, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="telefono :", font=("algerian", 18)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
tel_employee = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
tel_employee.grid(row=6, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="especialidad:", font=("algerian", 18)).grid(row=7, column=0, sticky="w", padx=(0, 10), pady=10)
especialidad_employee = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
especialidad_employee.grid(row=7, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="fecha_contrato:", font=("algerian", 18)).grid(row=8, column=0, sticky="w", padx=(0, 10), pady=10)
contrato_employee = ctk.CTkEntry(form_frame, width=250, font=("Arial", 18))
contrato_employee.grid(row=8, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="salario:", font=("algerian", 18)).grid(row=9, column=0, sticky="w", padx=(0, 10), pady=10)
salario_employee = ctk.CTkEntry(form_frame, width=250, font=("algerian", 12))
salario_employee.grid(row=9, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="fecha_nacimiento:", font=("algerian", 18)).grid(row=10, column=0, sticky="w", padx=(0, 10), pady=10)
fecha_employee = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
fecha_employee.grid(row=10, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="area_asignada :", font=("algerian", 18)).grid(row=11, column=0, sticky="w", padx=(0, 10), pady=10)
area_asignada_e = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
area_asignada_e.grid(row=11, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="fecha_fin_contrato:", font=("algerian", 18)).grid(row=12, column=0, sticky="w", padx=(0, 10), pady=10)
fin_employee = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
fin_employee.grid(row=12, column=1, sticky="w", pady=10)


button_frame = ctk.CTkFrame(tab3)
button_frame.pack(pady=20)


# Botones de acción
btn_save = ctk.CTkButton(button_frame, text="Guardar", font=("Arial", 12))
btn_save.pack(side=ctk.LEFT, padx=5)

btn_update = ctk.CTkButton(button_frame, text="Actualizar", font=("Arial", 12))
btn_update.pack(side=ctk.LEFT, padx=5)

btn_delete = ctk.CTkButton(button_frame, text="Eliminar", font=("Arial", 12))
btn_delete.pack(side=ctk.LEFT, padx=5)

btn_clear = ctk.CTkButton(button_frame, text="Limpiar", font=("Arial", 12))
btn_clear.pack(side=ctk.LEFT, padx=5)

#PESTAÑA5 (productos)

titulo = ctk.CTkLabel(tab4,text="FORMULARIO DE PRODUCTOS",font=("algerian", 30, "bold"))
titulo.pack(pady=20)

# Frame para contener el formulario
form_frame = ctk.CTkFrame(tab4)
form_frame.pack(pady=20, anchor="w", padx=50)


ctk.CTkLabel(form_frame, text="id_producto:", font=("algerian", 18)).grid(row=1, column=0, sticky="w", padx=(0, 10), pady=10)
idproducto = ctk.CTkEntry(form_frame, width=250, font=("algerian", 18))
idproducto.grid(row=1, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="nombre:", font=("algerian", 18)).grid(row=2, column=0, sticky="w", padx=(0, 10), pady=10)
nombre_product = ctk.CTkEntry(form_frame, width=250, font=("algerian", 18))
nombre_product.grid(row=2, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="tipo:", font=("algerian", 18)).grid(row=3, column=0, sticky="w", padx=(0, 10), pady=10)
tipo_product = ctk.CTkEntry(form_frame, width=250, font=("Arial", 18))
tipo_product.grid(row=3, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="unidad_medida:", font=("algerian", 18)).grid(row=4, column=0, sticky="w", padx=(0, 10), pady=10)
u_medida = ctk.CTkEntry(form_frame, width=250, font=("algerian", 12))
u_medida.grid(row=4, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="precio_producto:", font=("algerian", 18)).grid(row=5, column=0, sticky="w", padx=(0, 10), pady=10)
precio_product = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
precio_product.grid(row=5, column=1, sticky="w", pady=10)

ctk.CTkLabel(form_frame, text="impuestos_ventas :", font=("algerian", 18)).grid(row=6, column=0, sticky="w", padx=(0, 10), pady=10)
impuestos_ventas = ctk.CTkEntry(form_frame, width=250, font=("Arial", 12))
impuestos_ventas.grid(row=6, column=1, sticky="w", pady=10)


button_frame = ctk.CTkFrame(tab4)
button_frame.pack(pady=20)

# Botones de acción
btn_save = ctk.CTkButton(button_frame, text="Guardar", font=("Arial", 12))
btn_save.pack(side=ctk.LEFT, padx=5)

btn_update = ctk.CTkButton(button_frame, text="Actualizar", font=("Arial", 12))
btn_update.pack(side=ctk.LEFT, padx=5)

btn_delete = ctk.CTkButton(button_frame, text="Eliminar", font=("Arial", 12))
btn_delete.pack(side=ctk.LEFT, padx=5)

btn_clear = ctk.CTkButton(button_frame, text="Limpiar", font=("Arial", 12))
btn_clear.pack(side=ctk.LEFT, padx=5)


root.mainloop()
