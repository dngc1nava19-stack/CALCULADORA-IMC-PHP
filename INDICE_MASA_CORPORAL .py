#Crear un programa que pida al usuario su nombre, apellido paterno, apellido
#materno, edad, peso y estatura, desplegarlos en pantalla junto con su Índice de
#Masa Corporal (IMC).
#El programa no puede permitir que ningún dato quede vacío, además de
#asegurarse de que en los campos de edad, peso y estatura el usuario
#introduzca una cifra. Todo esto antes de proceder con el cálculo del IMC
#siguiendo la fórmula:
#Peso / estatura2 -> Peso sobre estatura al cuadrado



# FUNCION PARA SOLICITAR TEXTO EN EL CAMPO

def validacion_txt(mensaje):      
    while True:
        dato = input(mensaje)
        
        dato = dato.strip()

        if dato == "":   # DATO NULO (VACIO)
            print("Dato invalido.El campo no puede estar vacio ")

        valido = True
        for letra in dato:

            if letra.isalpha() == False and letra != " ":
                valido = False
                break


        if valido == True:
            return dato
        else:
            print("Dato invalido.Solo se permiten letras")  

#FUNCION PARA SOLICTAR DATO TIPO FLOTANTE             

def validacion_num (mensaje):   
    while True:
        dato = input(mensaje).strip() #TIPO DE DATO AL INGRESARLO

        if dato == "":
            print("Dato invalido. El campo no puede quedar vacío.")
            continue

        try:

            numero = float(dato)

            if numero > 0:
             return numero    #RETORNO DEL DATO 
            else:
                print("Dato invalido. Ingresa un numero mayor a 0.")

        except ValueError:
            print("Dato invalido. Solo se permiten números.")

#CAPTURA DE DATOS EN SU RESPECTIVA VARIABLE
#  
nombre = validacion_txt("Escribe tu nombre:")
apellido_p = validacion_txt("Escribe tu apellido paterno:")
apellido_m = validacion_txt("Escribe tu apellido materno:")
edad = validacion_num("Introduce tu edad:")
peso = validacion_num("Introduce tu peso en kg:")
estatura = validacion_num("Ingresa tu estatura en m:")

imc = peso/(estatura**2)



#DATOS IMPRESOS

print(f"Nombre completo: {nombre} {apellido_p} {apellido_m}")
print(f"Edad : {edad} años")
print(f"Peso: {peso} kg")
print(f"Estatura: {estatura} m")
print(f"Indice de masa coporal: {imc:.2f}")

#VALIDACION DE RANGO

if imc < 18.5:
    print("Bajos peso")

elif 18.5 <= imc <=24.9:
    print("Peso normal")

elif 25 <= imc <= 29.9:
    print("Sobrepeso")   

else:
    print("Obesidad")
