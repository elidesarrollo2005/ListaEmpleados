menuOpciones=0

#pasos para  crear una lista
#1. Se crea la variable y se iguala a corchetes
listaAprendiz = []


while menuOpciones != 3:
    print("Bienvenido a Empresa satrak")
    print("***************************")

    print("1. Digita 1 para registrar en Aprendiz")
    print("2. Digita 2 para ver la lista de aprendizes:")
    print("3. Digita 3 para Salir")

    menuOpciones=int(input("Digita una opcion:"))

    if menuOpciones == 1:
        print("🏟comenzamos a registarar un Aprendiz: \n")

        #Un producto es un diccionario (objeto)
        # pasos para crear un diccionario
        # 1. creamos la variable utilizando llaves
        diccionarioAprendiz = {}
        # 2. Agregamos valores y llaves al diccioanario
        diccionarioAprendiz["id"]=int(input("Digita el id del Aprendiz"))
        diccionarioAprendiz["nombre"]=input("Digita el nombre")
        diccionarioAprendiz["Edad"]=int(input("Digita la Edad"))
        diccionarioAprendiz["Telefono"]=int(input("Digita el telefono"))
        
        #3. Agregamos el diccionario a la lista
        listaAprendiz.append(diccionarioAprendiz)
        print("✅Aprendiz agregado correctamente\n")



    elif menuOpciones == 2:
        print("lista de aprendices agregados \n")
        if len(listaAprendiz) == 0:
            print("❌Aun no hay aprendices agregados\n")    
        else:
            for aprendiz in listaAprendiz:
                print(f"Id: {aprendiz['id']}, Nombre: {aprendiz['nombre']}, Edad: {aprendiz['Edad']}, Telefono: {aprendiz['Telefono']}")
            print("\n")


    elif menuOpciones == 3:
        print("⏳Saliendo \n")
    else:
        print("❌Aun no contamos con esa opcion...\n")