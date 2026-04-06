nombre=input("Escriba el nombre del producto: ")
valido = False
while not valido:
    entrada = input("Ingrese el precio del producto: ")
    try:
        precio = float(entrada)
        if precio >= 0:
            valido = True
        else:
            print("El precio no puede ser negativo.")
    except ValueError:
        print("Debe ingresar un número válido.")
valido = False
while not valido:
    entrada = input("Ingrese la cantidad del producto: ")
    try:
        cantidad = int(entrada)
        if cantidad >= 0:
            valido = True
        else:
            print("La cantidad no puede ser negativo.")
    except ValueError:
        print("Debe ingresar un número válido.")


costo_total=precio*cantidad
print("==RESUMEN DEL INVENTARIO==",
      "\nNombre del producto: ", nombre,
       "\n Precio unitario: ", precio,
       "\n Cantidad: ", cantidad,
       "\nCosto total calculado: " ,costo_total)