#TABLA 1
'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Sin estructuras de control
  2.- Sin funciones
'''
def sinestsinfun():
    print("\033c")
    num=int(input("Ingresa un numero para multiplicar"))
    result1=1*num
    print(f"1 X {num} = {result1}")
    result2=2*num
    print(f"2 X {num} = {result2}")
    result3=3*num
    print(f"3 X {num} = {result3}")
    result4=4*num
    print(f"4 X {num} = {result4}")
    result5=5*num
    print(f"5 X {num} = {result5}")
    result6=6*num
    print(f"6 X {num} = {result6}")
    result7=7*num
    print(f"7 X {num} = {result7}")
    result8=8*num
    print(f"8 X {num} = {result8}")
    result9=9*num
    print(f"9 X {num} = {result9}")
    result10=10*num
    print(f"10 X {num} = {result10}")

#TABLA 2
'''Crear un programa que calcule e imprima cualquier tabla de multiplicar
  Restricciones: 
  1.- Con estructuras de control 
  2.- Sin funciones
'''
def conestsinfun():
    print("\033c")
    num_tabla=int(input("dame un numero para obtener la tabla de multiplicar: "))
    for num in range(1,11):
        multi=num_tabla*num
        print(f"{num_tabla} X {num} = {multi}")

#Actividad 1 (con for con decremetnos de 10)
def act1():
    num_tabla=int(input("dame un numero para obtener la tabla de multiplicar: "))
    num=1
    for i in range(100,0,-10):
        multi=num_tabla*num
        print(f"{num_tabla} X {num} = {multi} ")
        num+=1

#Actividad 2 (con while con decremetnos de 10)
def act2():
    tab=int(input("dame un numero para obtener la tabla de multiplicar: "))
    i=100
    while i>=10:
        multi=tab*num
        print(f"{tab} X {num} = {multi} ")
        num+=1
        i-+10

#TABLA 3
'''Crear un programa que calcule e imprima cualquier tabla de multiplicar
  Restricciones: 
  1.- sin estructuras de control 
  2.- con funciones
'''
def sinestconfun():
    def calculo1():
        result1=1*num
        print(f"1 X {num} = {result1}")
        result2=2*num
        print(f"2 X {num} = {result2}")
        result3=3*num
        print(f"3 X {num} = {result3}")
        result4=4*num
        print(f"4 X {num} = {result4}")
        result5=5*num
        print(f"5 X {num} = {result5}")
        result6=6*num
        print(f"6 X {num} = {result6}")
        result7=7*num
        print(f"7 X {num} = {result7}")
        result8=8*num
        print(f"8 X {num} = {result8}")
        result9=9*num
        print(f"9 X {num} = {result9}")
        result10=10*num
        print(f"10 X {num} = {result10}")
    num=int(input("Ingresa un numero para multiplicar"))
    calculo1()

#TABLA 4
'''Crear un programa que calcule e imprima cualquier tabla de multiplicar
  Restricciones: 
  1.- con estructuras de control 
  2.- con funciones
'''
def conestconfun():
    def tabla(num_tab,n):
        num=1
        for num in range(1,11):
            multi=num_tabla*num
            print(f"{num_tabla} X {num} = {multi}")
            return 

        num_tabla=int(input("dame un numero para obtener la tabla de multiplicar: "))
        tabla()
