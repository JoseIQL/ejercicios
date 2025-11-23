productos = [
    ["Manzana", 100, 2],
    ["Banana", 80, 23]
]
carrito=[]
def mostrar_productos():
    print("\nProductos disponibles:")

    """
    for producto in productos:
        print(f"{producto[0]} - ${producto[1]} (Stock: {producto[2]})")
    """
    for i in range(len(productos)):
        print(f"{i+1}. {productos[i][0]} - ${productos[i][1]} (Stock: {productos[i][2]})")

def mostrar_carrito():
    print("\nProductos en carrito:")
    if len(carrito)==0:
        print("Carrito vacio")
    else:
        for producto in carrito:
            print(f"{producto[0]} - ${producto[1]} (Stock: {producto[2]})")

    

def validar_cantidad(cantidad, stock):
    if cantidad <= 0:
        print("La cantidad debe ser mayor a 0.")
        return False
    if cantidad > stock:
        print("No hay suficiente stock disponible.")
        return False
    return True

def comprar_producto(indice, cantidad):
    if validar_cantidad(cantidad, productos[indice][2]):
        total = productos[indice][1] * cantidad
        productos[indice][2] -= cantidad
        #revisar si ya esta en carrito
        carrito.append(productos[indice])
        print(f"Compra realizada. Total a pagar: ${total}")
        return True
    return False

def agregar_producto(nombre, precio, stock):
    if stock < 0 or precio < 0:
        print("No se pueden agregar valores negativos.")
        return
    productos.append([nombre, precio, stock])
    print(f"Producto '{nombre}' agregado con éxito.")

agregar_producto("Naranja", 120, 10)

print(productos)

mostrar_productos()
ingreso = "0"
while ingreso!="3":
    ingreso = input("Ingrese que desea realizar 1-ver carrito,2-agregar prodcuto a carrito, 3-finalizar")
    if ingreso =="1":
        mostrar_carrito()
    elif ingreso =="2":
        opcion = int(input("\nElegí el número de producto que querés comprar: ")) - 1

        if 0 <= opcion < len(productos):
            cantidad = int(input("¿Cuántas unidades querés comprar? "))
            comprar_producto(opcion, cantidad)
            mostrar_productos()
        else:
            print("Opción inválida.")

    else:
        print("Finaliza compra")

else:
    print("Fin del programa")
