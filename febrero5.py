from math import pi
#Calcular el area del circulo
#area =  pi * r * r
#Input radio
#Output area
#1.BEGIN
#2.GET radio
radio = float(input("Ingrese el radio "))
#3.pi <-- 3.1416
#4.area <-- pi * EXPT(radio, 2)
area = pi * pow(radio,2)
#5.OUTPUT area
print("El area es:",area)
#6.END