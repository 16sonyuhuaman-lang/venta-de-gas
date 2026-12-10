
# ==========================================
# SERVICIOS - CONEXION A SUPABASE
# ==========================================

from supabase import create_client, Client

# ==========================================
# CONEXION A SUPABASE
# ==========================================

URL = "https://rxnjsuilcqpdpghmtzqd.supabase.co"

KEY = "sb_publishable_A9mj6ojPtJ_VY9wKNp6cXg_WS3LqrVL"

db: Client = create_client(URL, KEY)


# ==========================================
# VALIDACIONES DE ENTRADA
# ==========================================

def pedir_texto(mensaje):

    while True:

        valor = input(mensaje).strip()

        if valor != "":
            return valor

        print("Error: Este campo no puede estar vacio.")


def pedir_entero(mensaje, minimo=None, maximo=None):

    while True:

        try:

            numero = int(input(mensaje))

            if minimo is not None and numero < minimo:
                print(f"Error: El valor debe ser mayor o igual a {minimo}.")
                continue

            if maximo is not None and numero > maximo:
                print(f"Error: El valor debe ser menor o igual a {maximo}.")
                continue

            return numero

        except ValueError:

            print("Error: Ingresa un numero entero valido.")


def pedir_float(mensaje, minimo=0.0):

    while True:

        try:

            numero = float(input(mensaje))

            if numero < minimo:
                print(f"Error: El valor no puede ser menor a {minimo}.")
                continue

            return numero

        except ValueError:

            print("Error: Ingresa un numero decimal valido.")


# ==========================================
# SELECTOR DE LISTAS
# ==========================================

def seleccionar_de_lista(titulo, registros, texto_item):

    if not registros:

        print(f"No hay registros disponibles en: {titulo}")
        return None

    print(f"\n--- {titulo} ---")

    for indice, item in enumerate(registros, start=1):

        print(f"{indice}. {texto_item(item)}")

    eleccion = pedir_entero(
        "Elige un numero de la lista: ",
        minimo=1,
        maximo=len(registros)
    )

    return registros[eleccion - 1]
