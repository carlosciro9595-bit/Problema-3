

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
     if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
     else:
        cantidad = 0

     return cantidad 

def registrar_inventario():
    print("==================================================")
    print("        SISTEMA DE AUDITORÍA DE INVENTARIO        ")
    print("==================================================")

    num_articulos = 0
    while num_articulos < 5:
        try:
            num_articulos = int(input("¿cuantos articulos desea registrar? (minimo 5): "))
            if num_articulos < 5:
                print("❌ error: por requerimiento, debe ingresar al menos 5 articulos.")
        except ValueError:
            print("❌ error: ingrese un numero entero valido.")

    matriz_inventario = []

    for i in range(num_articulos):
        print(f"\n--- Articulo #{i + 1} ---")
        codigo = input("codigo articulo: ").strip().upper()
        nombre = input("nombre del articulo: ").strip()

        while True:
            try:
                stock_actual = int(input("stock actual en bodega: "))
                stock_minimo = int(input("stock minimo requerido: "))
                if stock_actual >= 0 and stock_minimo >= 0:
                    break
                print("❌ error: los valores de stock no pueden ser negativos.")
            except ValueError:
                print("❌ error: ingrese numeros enteros validos.")

        fila = [codigo, nombre, stock_actual, stock_minimo]
        matriz_inventario.append(fila)

    return matriz_inventario

def imprimir_lista_pedidos(matriz_articulos):
    print("\n==================================================")
    print("                LISTA DE PEDIDOS                  ")
    print("==================================================")
    print(f"{'NOMBRE DEL ARTICUCULO':<25} / {'CANTIDAD A PEDIR':<15}")
    print("--------------------------------------------------")

    for fila in matriz_articulos:
        nombre_articulo = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]
        cantidad_exacta = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        print(f"{nombre_articulo:<25} / {cantidad_exacta:<15}")

    print("==================================================\n")

def main():
    datos_matriz = registrar_inventario()
    imprimir_lista_pedidos(datos_matriz)

if __name__ == "__main__":
   main()

   