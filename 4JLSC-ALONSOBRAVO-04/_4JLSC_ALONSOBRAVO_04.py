import math
class figuraGeometrica:
    def _init_(self):
        pass
    def descripcion(self):
        return "soy una figura geometrica"
    def area(self):
        return 0
  
class Cuadrilatero(figuraGeometrica):
        def __init__(self,base,altura):
            self.base = base
            self.altura =altura
        def descripcion(self):
            return "Cuadrilatero"
        def area(self):
            return (self.base * self.altura)

class Triangulo(figuraGeometrica):
    def __init__(self,base,altura):
        self.base = base
        self.altura = altura
    def descripcion(self):
        return "Triangulo"
    def area(self):
        return (self.base * self.altura)/2
class Circulo(figuraGeometrica):
    def __init__(self,radio):#, altura):
        self.radio = radio
        #self.altura =altura
    def descripcion(self):
        return "Circulo"
    def area(self):
        return 3.1416 *(self.radio * self.radio)
        #return math.pi *(self.radio **2)
    ##return super().descripcion()

def main():
    print("selecciona la figura geometrica")
    print("1. Cuadrilatero")
    print("2. Triangulo")
    print("3. Circulo")
    try:
        opcion=int(input("igrese el valor del 1 al 3 : \n"))
    except ValueError:
        print("Ingrese un valor correcto")
        return
    if opcion ==1:
        try:
            base = float(input("ingrese el valor de la tabla:"))
            altura = float(input("ingrese el valor de la altura:"))
            figura =Cuadrilatero(base, altura)
        except ValueError:
            print("Ingrese los valores corectos para el Cuadrilatero")
            return
    elif opcion ==2:
        try:
            base =float(input("Ingrese el valor de la base:"))
            altura =float(input("Ingrese el valor de la altura:"))
            figura =Triangulo(base, altura)
            ##print("")
        except ValueError:
            print("Error: Ingrese valores correctos para el triangulo")
            return
    elif opcion ==3:
        try:
            radio = float(input("Ingrese el valor del radio:"))
            figura= Circulo(radio)
        except ValueError:
            print("Error : Ingrese valores validos para el circulo:")
            return
    else:
        print("opcion invalida")
        return
    print(figura.descripcion())
    print(f"El area es:{figura.area():.2f}")
if __name__=="__main__":
    main()

