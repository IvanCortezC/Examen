def validar_nombre(texto):
    while True:
        nombre = input(f"Ingrese {texto}: ")
        if nombre == "" or " " in nombre:
            print("Ingrese un nombre válido")
        else:
            return nombre
        
def validar_entero(min,max,texto):
    while True:
        try:
            num = int(input(f"Ingrese {texto}"))
            if min <= num <= max:
                return num
            else:
                print(f"Ingrese entre {min} - {max}")
        except:
            print("Ingrese un número válido")


def leer_opcion():
    validar_entero(1,6,"opción: ")

def stock_plataforma(plataforma):
    validar_nombre("plataforma").lower()
    if validar_nombre == plataforma:
        return plataforma

def validar_clasificacion():
    clas = str(input("Ingrese calificación (E,T,M): "))
    if clas == "E" or clas == "T" or clas == "M":
        print("Clasificación agregada")
        return clas
    else:
        print("Ingrese una clasificación válida")

def validar_multiplayer():
    mp = input("Es multiplayer? (s/n): ")
    if mp == "s":
        return True
    else:
        return False


def codigo(juegos_lista):
    validar_nombre("código")
def titulo(juegos_lista):
    validar_nombre("título")
def plataforma(juegos_lista):
    validar_nombre("plataforma")
def genero(juegos_lista):
    validar_nombre("género")
def clasificacion(juegos_lista):
    validar_clasificacion()
def multiplayer(juegos_lista):
    validar_multiplayer()
def editor(juegos_lista):
    validar_nombre("editor")
def precio(juegos_lista):
    validar_entero(0,999999, "precio")
def stock(juegos_lista):
    validar_entero(0,999,"stock")

def agregar_juego(codigo,titulo,plataforma,genero,clasificacion,multiplayer,editor,precio,stock):
    juegos = {
        "Código" : codigo(),
        "Título" : titulo(),
        "Plataforma" : plataforma(),
        "Género" : genero(),
        "Clasificación" : clasificacion(),
        "Multiplayer" : multiplayer(),
        "Editor" : editor(),
        "Precio" : precio(),
        "Stock" : stock()
    }
    gamehub.append(juegos)

def buscar_codigo(codigo):
    nombre = validar_nombre("codigo")
    for juegos in codigo:
        if juegos["codigo"] == nombre:
            print("El código existe")
            return True
        else:
            print("El código no existe")
            return False

def actualizar_precio(codigo, nuevo_precio):
    buscar_codigo()
    if codigo == True:
        act = int("Ingrese el nuevo precio: ")

def busqueda_precio(p_min,p_max):
    p_min = int(input("Ingrese precio mínimo"))
    p_max = int(input("Ingrese precio máximo"))
    for juegos in gamehub:
        if juegos["precio"] > p_min and juegos["precio"] < p_max:
            print(f"Juego: {juegos["nombre"]}")
            print(f"Precio: {juegos["precio"]}")

def eliminar_juego(codigo):
    buscar_codigo()
    if buscar_codigo == True:
        codigo.remove(juegos)
