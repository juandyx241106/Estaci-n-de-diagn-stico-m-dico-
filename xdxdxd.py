import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="sistema_medico_simi"
)

cursor = conexion.cursor()

print("=================================")
print("        SISTEMA MEDICO SIMI      ")
print("=================================")


# ---------------------------------
# REGISTRAR PACIENTE
# ---------------------------------

def registrar_paciente():

    nombre = input("Nombre: ")
    documento = input("Documento: ")

    try:

        cursor.execute(
        "INSERT INTO pacientes(nombre,documento) VALUES(%s,%s)",
        (nombre,documento)
        )

        conexion.commit()
        print("Paciente registrado")

    except:

        print("Documento ya registrado")


# ---------------------------------
# AGREGAR SINTOMAS
# ---------------------------------

def agregar_sintomas():

    documento=input("Documento paciente: ")

    cursor.execute(
    "SELECT id_paciente,nombre FROM pacientes WHERE documento=%s",
    (documento,)
    )

    paciente=cursor.fetchone()

    if paciente is None:
        print("Paciente no encontrado")
        return

    id_paciente=paciente[0]
    print("Paciente:",paciente[1])

    while True:

        sintoma=input("Sintoma: ")

        cursor.execute(
        "SELECT id_sintoma FROM sintomas WHERE nombre_sintoma=%s",
        (sintoma,)
        )

        resultado=cursor.fetchone()

        if resultado:

            id_sintoma=resultado[0]

        else:

            cursor.execute(
            "INSERT INTO sintomas(nombre_sintoma) VALUES(%s)",
            (sintoma,)
            )

            conexion.commit()
            id_sintoma=cursor.lastrowid

        cursor.execute(
        "INSERT INTO paciente_sintomas(id_paciente,id_sintoma) VALUES(%s,%s)",
        (id_paciente,id_sintoma)
        )

        conexion.commit()

        cont=input("Agregar otro sintoma? (s/n) ")

        if cont.lower()!="s":
            break


# ---------------------------------
# ELIMINAR SINTOMA
# ---------------------------------

def eliminar_sintoma():

    documento=input("Documento paciente: ")
    sintoma=input("Sintoma a eliminar: ")

    cursor.execute(
    "SELECT id_paciente FROM pacientes WHERE documento=%s",
    (documento,)
    )

    paciente=cursor.fetchone()

    if paciente is None:
        print("Paciente no encontrado")
        return

    cursor.execute("""
    DELETE ps FROM paciente_sintomas ps
    JOIN sintomas s ON ps.id_sintoma=s.id_sintoma
    WHERE ps.id_paciente=%s AND s.nombre_sintoma=%s
    """,(paciente[0],sintoma))

    conexion.commit()

    if cursor.rowcount==0:
        print("El paciente no tiene ese sintoma")
    else:
        print("Sintoma eliminado")


# ---------------------------------
# ELIMINAR PACIENTE
# ---------------------------------

def eliminar_paciente():

    documento=input("Documento paciente: ")

    cursor.execute(
    "SELECT nombre FROM pacientes WHERE documento=%s",
    (documento,)
    )

    paciente=cursor.fetchone()

    if paciente is None:
        print("Paciente no encontrado")
        return

    confirm=input(f"Eliminar paciente {paciente[0]}? (s/n) ")

    if confirm.lower()=="s":

        cursor.execute(
        "DELETE FROM pacientes WHERE documento=%s",
        (documento,)
        )

        conexion.commit()

        print("Paciente eliminado")


# ---------------------------------
# DIAGNOSTICO
# ---------------------------------

def diagnosticar():

    documento=input("Documento paciente: ")

    cursor.execute(
    "SELECT id_paciente FROM pacientes WHERE documento=%s",
    (documento,)
    )

    paciente=cursor.fetchone()

    if paciente is None:
        print("Paciente no encontrado")
        return

    id_paciente=paciente[0]

    cursor.execute("""
    SELECT id_sintoma
    FROM paciente_sintomas
    WHERE id_paciente=%s
    """,(id_paciente,))

    sintomas_paciente=[s[0] for s in cursor.fetchall()]

    if len(sintomas_paciente)==0:
        print("El paciente no tiene sintomas registrados")
        return

    cursor.execute("SELECT * FROM enfermedades")
    enfermedades=cursor.fetchall()

    resultados=[]

    for enfermedad in enfermedades:

        id_enf=enfermedad[0]

        cursor.execute(
        "SELECT id_sintoma,peso FROM enfermedad_sintomas WHERE id_enfermedad=%s",
        (id_enf,)
        )

        datos=cursor.fetchall()

        total=0
        coincidencia=0

        for s in datos:

            total+=s[1]

            if s[0] in sintomas_paciente:
                coincidencia+=s[1]

        if total>0:

            prob=coincidencia/total

            resultados.append(
            (enfermedad[1],prob,enfermedad[2])
            )

    resultados.sort(key=lambda x:x[1],reverse=True)

    print("\n===== DIAGNOSTICO SIMI =====\n")

    for r in resultados[:3]:

        print("Enfermedad:",r[0])
        print("Probabilidad:",round(r[1]*100,2),"%")
        print("Tratamiento:",r[2])
        print("----------------------")


# ---------------------------------
# MENU
# ---------------------------------

while True:

    print("\n1 Registrar paciente")
    print("2 Agregar sintomas")
    print("3 Eliminar sintoma")
    print("4 Eliminar paciente")
    print("5 Diagnosticar")
    print("6 Salir")

    op=input("Opcion: ")

    if op=="1":
        registrar_paciente()

    elif op=="2":
        agregar_sintomas()

    elif op=="3":
        eliminar_sintoma()

    elif op=="4":
        eliminar_paciente()

    elif op=="5":
        diagnosticar()

    elif op=="6":
        break

conexion.close()