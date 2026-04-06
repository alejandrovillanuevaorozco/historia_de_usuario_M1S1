## Validación de entrada de productos

### Propósito
Código para capturar y validar datos de productos (nombre, precio, cantidad) con cálculo automático del costo total.

### Flujo de ejecución
nombre ← input("Escriba el nombre del producto: ")

precio ← validar_numero_positivo("Precio del producto: ")

cantidad ← validar_numero_positivo("Cantidad del producto: ")

costo_total ← precio * cantidad

Mostrar resumen del producto

### Funcionalidades

| Función | Descripción | Validaciones |
|---------|-------------|--------------|
| Captura nombre | Texto libre | Sin validación |
| Validación precio | Número decimal ≥ 0 | Solo números, No negativos |
| Validación cantidad | Número entero ≥ 0 | Solo números, No negativos |
| Cálculo costo | precio × cantidad | Automático |

### Manejo de errores
"abc" → "Debe ingresar un número válido."
"-5" → "El precio no puede ser negativo."
"0.5" → precio = 0.5 ✓
"10" → precio = 10.0 ✓

### Ejemplo de ejecución
Escriba el nombre del producto: Laptop Dell
Ingrese el precio del producto: abc
Debe ingresar un número válido.
Ingrese el precio del producto: -100
El precio no puede ser negativo.
Ingrese el precio del producto: 1500.50
Ingrese la cantidad del producto: 5

==RESUMEN DEL INVENTARIO==
Nombre del producto: Laptop Dell
Precio unitario: 1500.5
Cantidad: 5
Costo total calculado: 7502.5

### Estructura del código

```python
# 1. Captura básica
nombre = input("Escriba el nombre del producto: ")

# 2. Validación precio (while + try/except)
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

# 3. Validación cantidad (igual que precio pero int)
# ...

# 4. Cálculo y resumen
costo_total = precio * cantidad
print("==RESUMEN DEL INVENTARIO==",
      "\nNombre del producto:", nombre,
      "\nPrecio unitario:", precio,
      "\nCantidad:", cantidad,
      "\nCosto total calculado:", costo_total)
```
### Ventajas del código actual
- Validación robusta contra entradas inválidas
- Previene valores negativos en precio y cantidad
- Bucle continuo hasta obtener datos válidos
- Cálculo automático del costo total
- Presentación clara del resumen final