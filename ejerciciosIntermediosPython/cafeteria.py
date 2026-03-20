'''En una cafeteria venden:
- Café = 4000
- Té = 3500
- Jugo = 5000
Pide al usuario qué bebida quiere y cuántas unidades desea comprar.
Luego muestra el total a pagar.'''

# Practica: Condicionales, Variables, Multiplicación.

totalOrden = 0
bebidas = {'Café':4000,'Té':3500,'Jugo':5000}
orden = []
control = ""

while control != "salir":
    if  
        bebida = str(input(f'¿Que bebida desea tomar? {bebidas}'))
        cantidad = int(input(f'¿Cuantas bebidas desea? '))
    
        control = input("Escribe algo (o 'salir' para terminar): ").lower()

        orden.append(bebida)
    
    totalOrden = (orden[1])+ totalOrden
    print(totalOrden)