#UNA VEZ CREADA AUTO IMPORTAMOS...
from auto import Auto
import time #PONGO MODULO STANDARD DE PYTHON...

#Definimos la clase normal como un simple OPP!!!...
# y comenzamos a crear la base de loq ue sera un menu con opciones a ejecutar... 
class Menu:
    def __init__(self , conexion):
        self.conexion = conexion

    #definimos un metodo menu con sus atributos...
    #parte frontend de consola...
    def mostrar_menu(self):
        while True:
            print("╔===============================================╗")
            print("=== Bienvenido al Menu de la Agencia de Autos ===")
            print("╚===============================================╝")
            print(" ")
            print("Selecciona una opcion:")
            print(f"1- Registrar Auto || 2- Listar Auto || 3- Buscar Auto || 4- Eliminar Auto || 5- Salir de Menu") #falta!!! editar auto...

            #Creo la variable para seleccion...
            #en este punto se es la ejecucion de lo que queremos comenzar a realizar...
            #por medio de condicionales...
            opcion = input("\n")

            if opcion == "1":
                print("Ingresando para registrar  nuevo vehiculo espere por favor...")
                time.sleep(1.5)
                self.Registrar_Auto()
            
            if opcion == "2":
                print("Listando autos...")
                time.sleep(1)
                self.Listar_Auto()

            #Solo para salir completamente del sistema...
            if opcion == "5":
                print ("saliendo del menu...")
                time.sleep(2)
                print("Muchas gracias por Utilizar Nuestro Sistema!!!")
                break

    #IMPORTANTE!!! comenzmos a escribir las instancias (metodos) de la clase Menu aqui...
    # Resumen: los def aqui son metodos de la instancia clase Menu
    def Registrar_Auto(self):
        while True:
            marca = input("Ingresa la marca del auto \n")
            modelo =input("Ingresa el modelo \n")
            patente = input("Ingresa codig de patente \n")
        
            while True:
                try:
                    anio= int(input("Ingresa el año del vehiculo \n"))
                    break
                except ValueError:
                    print("EL AÑO DEBE SER EN NUERO ENTEROS.!!!")
                    continue
            
            while True:
                tipo = input("nuevo / usado \n").lower()
                if tipo in ('nuevo' , 'usado'):
                    break
                else:
                    print("ERROR... SOLO MARUQE (NUEVO / USADO)!!!")
                    continue
            
            while True:
                try:
                    precio_str= input("ingrese el precio del vehiculo \n")
                    precio_str = precio_str.replace(".", "").replace("," , "")
                    precio = float(precio_str)
                    break
                except ValueError:
                    print("el precio deben ser numeros!!! \n")
                    continue

            while True:
                estado = input("disponible / vendido \n").lower()
                if estado in ('disponible' , 'vendido'):
                    break
                else:
                    print("seleccione entre vendido o disponible !!! \n")
                    continue
            
            auto_nuevo= Auto(marca , modelo , patente , anio , tipo , precio , estado)
            cursor = self.conexion.cursor()
            query =""" 
            INSERT INTO autos (marca, modelo, patente, anio, tipo, precio, estado)
            VALUES (%s, %s, %s, %s, %s, %s, %s )
            """

            valores = (
                auto_nuevo.marca,
                auto_nuevo.modelo,
                auto_nuevo.patente,
                auto_nuevo.anio,
                auto_nuevo.tipo,
                auto_nuevo.precio,
                auto_nuevo.estado,
                )
            cursor.execute(query , valores)
            self.conexion.commit()
            


            print("Vehiculo registrado en la base de datos!!!")
            otro=input("Desea registrar otro vehiculo? (s/n) \n").lower()
            if otro != "s":
                break
    
    def Listar_Auto(self):
        cursor=self.conexion.cursor() #Canala para hablar y ejecutar consultas (queries...)con la base de datos...
        query = "SELECT * FROM autos"
        cursor.execute(query)
        autos = cursor.fetchall()

        if not autos:
            print("NO HAY AUTOS REGISTRADOS!!! \n")
            return
        
        print(f"╔═══════════════════════════════════════╗")
        print("  LISTA DE VEHICULOS EN GENERAL")
        print(f"╚═══════════════════════════════════════╝")
        for auto in autos:
            print(f"╔═══════════════════════════════════════╗")
            print(f"║ID: {auto[0]}")                        
            print(f"║Marca: {auto[1]}")                
            print(f"║Modelo: {auto[2]}")
            print(f"║Patente: {auto[3]}")
            print(f"║Anio: {auto[4]}")
            print(f"║Tipo: {auto[5]}")
            cambio_formato_precio = f"{auto[6]:,.0f}".replace(",", ".")
            print(f"║Precio: {cambio_formato_precio}")
            print(f"║Estado: {auto[7]}")
            print(f"╚═══════════════════════════════════════╝")
            print("-" * 40)

    


