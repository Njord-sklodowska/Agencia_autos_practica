# Agencia de Autos - Proyecto CRUD (Python + MySQL)

práctica de un sistema **CRUD** para gestionar una agencia de autos.  
Permite **registrar, listar, buscar y eliminar vehículos** utilizando Python y MySQL.

...

## Tecnologías utilizadas
- Python 3
- MySQL (XAMPP o local)
- mysql-connector-python
- Git y GitHub

...

## Estructura del proyecto
agencia_autos/
├── main.py # Punto de entrada del programa
├── menu.py # Lógica del menú e interacción con el usuario
├── conexion.py # Conexión a la base de datos
├── auto.py # Clase Auto (modelo del vehículo)
├── venv/ # Entorno virtual (ignorado por Git)
└── README.md # Este archivo

...

1. Configuración de la Base de Datos

2. Crear una base de datos llamada:
- agencia_autos

# Crear la tabla autos con las siguientes columnas: (osea 1 tabla de 8 columnas)

- id INT AUTO_INCREMENT PRIMARY KEY
- marca VARCHAR(50)
- modelo VARCHAR(50)
- patente VARCHAR(20)
- anio INT
- tipo VARCHAR(10)
- precio FLOAT
- estado VARCHAR(10)
