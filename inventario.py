print("inicio")
#solicitar nombre del producto
nombre_pro = input("diga el nombre del producto: ")
#solicitar precio del producto
precio = float(input("cual es el precio del producto: "))
#solicitar cantidad del producto
cantidad = int(input("cual es la cantidad del producto: "))
#multiplica precio por cantidad y lo almacena en la variable coto_total
costo_total = (precio * cantidad)
#evalua si precio o cantidad son menores a 0
if precio <0 or cantidad <0:
    print("precio no valido")
else:
    print(f"su precio a pagar es {int(costo_total)}, por su poducto que es {nombre_pro}")

#este programa le pide al usuario el nombre del producto y la cantidad para el final darle su precio a pagar
