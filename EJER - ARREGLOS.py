import random

class Ventas:
    def __init__(self, filas, columnas):
        self.matriz = [[0 for _ in range(columnas)] for _ in range(filas)]
        self.filas = filas
        self.columnas = columnas

    def insertar(self, fila, columna, valor):
        self.matriz[fila][columna] = valor

    def buscar(self, valor):
        for i in range(self.filas):
            for j in range(self.columnas):
                if self.matriz[i][j] == valor:
                    return f"Encontrado en Mes {i+1}, Departamento {j+1}"
        return "No encontrado"

    def eliminar(self, fila, columna):
        self.matriz[fila][columna] = 0

    def mostrar(self, meses, departamentos):
        print(f"{'Mes':<12}", end="")
        for dep in departamentos:
            print(f"{dep:<12}", end="")
        print()
        for i in range(self.filas):
            print(f"{meses[i]:<12}", end="")
            for j in range(self.columnas):
                print(f"{self.matriz[i][j]:<12}", end="")
            print()


meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
         "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
departamentos = ["Ropa", "Deportes", "Juguetería"]

ventas = Ventas(len(meses), len(departamentos))

for i in range(len(meses)):
    for j in range(len(departamentos)):
        ventas.insertar(i, j, random.randint(1000, 5000))

print("=== TABLA DE VENTAS ===")
ventas.mostrar(meses, departamentos)

print("\n=== Buscar valor 3000 ===")
print(ventas.buscar(3000))

print("\n=== Eliminar venta de Mayo - Deportes ===")
ventas.eliminar(4, 1) 
ventas.mostrar(meses, departamentos)
