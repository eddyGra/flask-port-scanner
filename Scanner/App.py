#==================================================================
# Escaner de Puertos con Flask
# Autor: Eduardo Porras
# Descripción: Este código implementa un escáner de puertos utilizando Flask para la interfaz web y sockets para la detección de puertos abiertos.#
#=================================================================
from flask import Flask, render_template, request, jsonify # Importamos las librerías necesarias para Flask y sockets.
import socket # Importamos la librería socket para realizar conexiones de red.
import threading # Importamos la librería threading para manejar múltiples hilos de ejecución.

app = Flask(__name__) # Creamos una instancia de la aplicación Flask.

def escanear_puerto(ip, puerto, abiertos):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    resultado = sock.connect_ex((ip, puerto))
    sock.close()
    if resultado == 0:
        abiertos.append(puerto)

@app.route('/') # Definimos la ruta principal de la aplicación que renderiza el template index.html.
def index():
    return render_template('index.html') # Renderizamos el template index.html que contiene el formulario para ingresar la dirección IP a escanear.

@app.route('/escanear', methods=['POST']) # Definimos la ruta /escanear que se encargará de recibir la solicitud POST con la dirección IP a escanear.
def escanear():
    ip = request.json['ip'] # Obtenemos la dirección IP del cuerpo de la solicitud JSON.
    abiertos = []
    hilos = []
    for puerto in range(1, 1000): # Iteramos sobre un rango de puertos (1-999) para escanear cada uno de ellos.
        hilo = threading.Thread(target=escanear_puerto, args=(ip, puerto, abiertos))
        hilos.append(hilo)
        hilo.start()
    for hilo in hilos: # Esperamos a que todos los hilos terminen su ejecución antes de continuar.
        hilo.join()
    abiertos = [p for p in abiertos if p != 53]
    return jsonify({'puertos': sorted(abiertos)}) # Devolvemos una respuesta JSON con la lista de puertos abiertos encontrados, excluyendo el puerto 53.

if __name__=='__main__': # Verificamos si el script se está ejecutando directamente y no importado como módulo.
    app.run(debug=True)