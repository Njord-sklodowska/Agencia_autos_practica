import mysql.connector

# Crucial genero un "block" para hacer de conector con sql...
def crear_conexion():
    try:
        conexion = mysql.connector.connect(
        host ="localhost",
        port = 3306,
        user = "root",
        password = "",
        database = "agencia_autos",
        )
        return conexion
    
    #NOTA: DEJO ESTE ESPACIO PARA QUE PONGAN PARA COMPROBAR QUE LA CONEXION...
    # SE HAYA REALIZADO CORRECTAMENTE...

    except mysql.connector.Error as error:
        print(f"Error para conectar con la Base de Datos: {error}")
        return conexion
    