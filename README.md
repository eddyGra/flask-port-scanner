#Local port scanner (Flask & Sockets)

Un escaner de puertos web ligero, rápido y con estetica de terminal clásica, desarrollado en Python utilizando **Flask** para el backend y **Sockets multihilo** para un analisis veloz de la red.
---
###Caracteristicas

**Interfaz web:** Diseño intuitivo con temática *matrix*
**Escaneo multihilo** Utiliza hilos (`threading`) en Python para analizar multiples puertos de forma simultanea, reduciendo drásticamente el tiempo de espera.
**Rango ajustable** Por defecto analiza los primeros 1000 puertos.
**Filtro de Seguridad** Excluye automáticamente ciertos puertos del reporte final por optimización o reglas logicas del backend.

---

## Requisitos previos

Antes de comenzar, asegurate de tener instalado **Python3.x** en tu sistema.

--Instalación y configuración

Sigue estos pasos para clonar y ejecutar el proyecto de manera local:

1. **Clona el repositorio.

\\\bash
git clone https://github.com/eddyGra/flask-port-scanner

2. Crea un entorno virtual (recomendado)

  Bash
  #Linux/macOS
  python3 -m venv venv
  source venv/bin/activate

  #Windows
  python3 -m venv venv
  venv\Scripts\activate

3. Instala las dependencias
   Este proyecto utiliza principalmente la librería standar de Python (socket.threading).
   solo es necesario instalar Flask

   Bash

   pip install Flask

   Asegurate de la estructura de carpetas se vea así para que Flask funcione correctamente.

├── app.py
├── templates/
│   └── index.html
└── README.md

  **USO**

  Bash
  python3 app.py
  Abre tu navegador web e ingresa a http://127.0.0.1:5000/
  introduce la dirección IP que quieres auditar (por ejemplo 127.0.0.1 para tu maquina local)


---
### **IMPORTANTE** ###
ESTA HERRAMIENTA FUE DESARROLLADA EXCLUSIVAMENTE CON FINES EDUCATIVOS Y DE AUDITORIA DE SEGURIDAD LOCAL.
EL ESCANEO DE PUERTOS SIN AUTORIZACION PREVIA EN REDES O INFRAESTRUCTURAS AJENAS ES ILEGAL. EL DESARROLLADOR NO SE HACE 
RESPONSABLE DEL USO INDEBIDO O DE LOS DAÑOS CAUSADOS POR ESTE SOFTWARE.

ENG

#Local Port Scanner (Flask & Sockets)

A lightweight, fast web-based port scanner with a classic terminal interface, developed in Python using Flask for the backend and multithreaded Sockets for rapid network analysis.

---##Features

**Web Interface:** Intuitive matrix-themed design
**Multithreaded Scanning:** Uses Python threading to scan multiple ports simultaneously, drastically reducing wait time.

**Adjustable Range:** By default, scans the first 1000 ports.

**Security Filter:** Automatically excludes certain ports from the final report based on optimization or backend logic rules.

---

## Prerequisites

Before starting, ensure you have Python 3.x installed on your system.

--Installation and Configuration

Follow these steps to clone and run the project locally:

1. **Clone the repository.

\\\bash
git clone https://github.com/eddyGra/flask-port-scanner

2. Create a virtual environment (recommended)

Bash

#Linux/macOS
python3 -m venv venv
source venv/bin/activate

#Windows

python3 -m venv venv
venv\Scripts\activate

3. Install dependencies

This project primarily uses the Python standard library (socket.threading).

You only need to install Flask.

Bash

pip install Flask

Make sure the folder structure looks like this for Flask to function correctly.

├── app.py
├── templates/
│ └── index.html
└── README.md

**USAGE**

Bash
Python 3 app.py

Open your web browser and go to http://127.0.0.1:5000/
Enter the IP address you want to audit (for example, 127.0.0.1 for your local machine)

---
### **IMPORTANT** ###
THIS TOOL WAS DEVELOPED EXCLUSIVELY FOR EDUCATIONAL AND LOCAL SECURITY AUDITING PURPOSES.
SCANNING PORT PORTS WITHOUT PRIOR AUTHORIZATION ON OTHER PEOPLE'S NETWORKS OR INFRASTRUCTURE IS ILLEGAL. THE DEVELOPER IS NOT RESPONSIBLE FOR MISUSE OR DAMAGE CAUSED BY THIS SOFTWARE.






  
