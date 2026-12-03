from click import option


print("======================================================")
print("==========mi calculadora de la marca pajaro===========")
print("======================================================")

while True:
    print("")
    print("operacion que quieras")
    print("a.sumar")
    print("b.restar")
    print("c.multiplicacion")
    print("d.divicion")
    print("e.potencia")
    print("f.radicacion")
    print("g.adioscito")
    print("-----------------------------")

    opcion = input("elige la option q desees:  ")

    if (opcion == "a"):
        num1 = input("ingresa el primer numerito: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numerito: ")
        num2 = int(num2)
        print("el resultado de la suma essssss",num1 + num2)

    elif opcion == "b":
        num1 = input("ingresa el primer numerito:  ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numerito:  ")
        num2 = int(num2)
        print("el resultado de la resta esssssss",num1-num2)

    elif opcion == "c":
        num1 = input("ingresa el primer numerito:  ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numerito:  ")
        num2 = int(num2)
        print("el resultado del la multiplicacion esssss...",num1*num2)

    elif opcion == "d":
        num1 = input("ingresa el primer numerito:  ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numerito:  ")
        num2 = int(num2)
        print("el resultado de la divicion esssss...",num1/num2)

    elif opcion == "e":
        num1 = input("ingresa el primer numerito:  ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numerito:  ")
        num2 = int(num2)
        print("el resultado de la potencia esssss...",num1**num2)

    elif opcion == "f":
        num1 = input("ingresa el primer numerito:  ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numerito:  ")
        num2 = int(num2)
        print("el resultado de la radicacion esssss...",num1**(1/num2))

    elif opcion == "g":
        print("gracias por usar mi calculadora de la marca pajaaaro")
        break

    else:
        print("fallaste jajajajjaujjajajkajiajjajajajajajajajajajj.")


print("======================================================================")
print("======================ASTA LUEGO AMIGITOOOO ==========================")
print("======================================================================")
         