
#Convertir el archivo de Excel en el formato .CSV
#Leer los datos del archivo .CSV y cargarlos en un diccionario.
#Mostrar por pantalla los datos completos de las personas con apellido Gomez.
#Cear un nuevo archivo .CSV y guardar los datos de las personas que 
# tienen residencia en la ciudad de Santa Fe o Cordoba.

def obtener_datos_csv(archivo):
    separador =","
    datos_personales = []
    with open(archivo,"r", encoding="utf-8") as x:
        encabezado = x.readline().strip().split(separador)

        for linea in x:
            linea = linea.strip()
            columnas =linea.split(separador)

            if len(columnas) < len(encabezado):
                continue
            persona = {
                "Dni": columnas[0],
                "Nombre": columnas[1],
                "Apellido": columnas[2],
                "email": columnas[3],
                "Fecha de Nacimiento": columnas[4],
                "Lugar de Residencia": columnas[5],
            }
            datos_personales.append(persona)

    return datos_personales


def mostar_apellido_gomez(datos_personales):
    print("Las personas de apellido Gomez son: \n")
    for persona in datos_personales:
        if persona["Apellido"].strip().lower()== "gomez":
            print(persona)


def guardar_datos_residencia(datos_personales, persina_santafe_cordoba):
    filtro =[]
    for  persona in datos_personales:
        residencia =persona["Lugar de Residencia"].strip().lower()
        if residencia in ("santa fe", "cordoba"):
            filtro.append(persona)

    if len(filtro) > 0:
        with open(persina_santafe_cordoba, "w", encoding = "utf-8") as x:
            x.write("Dni,Nombre,Apellido, email, Fecha de Nacimiento,Lugar de Residencia\n")
            for persona in filtro:
                linea = ",".join([
                    persona["Dni"],
                    persona["Nombre"],
                    persona["Apellido"],
                    persona["email"],
                    persona["Fecha de Nacimiento"],
                    persona["Lugar de Residencia"]
                ])
                x.write(linea+"\n")
        print(f"\n Archivo {persina_santafe_cordoba} creado con exito")
    else: print("\n No hay personas de Santa fe o Cordoba  que guardar")


datos = obtener_datos_csv("recursosPython1.csv")
mostar_apellido_gomez(datos)
guardar_datos_residencia(datos, "persona_santafe_cordoba.csv")