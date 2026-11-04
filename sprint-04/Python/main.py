# Autor: Juan Jose Abreu Socorro

"""
Asistente local de IA Generativa con Ollama (modo avanzado).
El menú permanece activo hasta que se elige la opción 0.
Funciones: detectar Ollama, comprobar el servicio, listar modelos,
configurar prompts/temperatura y usar texto.txt como contexto.
"""

import shutil
import sys

from ollama import Client, ResponseError

TEMPERATURA_INICIAL = 0.2   # se puede cambiar desde el menú (opción 6)
NUM_CTX = 8192

MODELOS_RECOMENDADOS = [
    "qwen2.5:1.5b",
    "llama3.2:latest",
    "granite4.1:3b",
    "phi3-local:latest",
    "qwen3:4b"
]

# ----------------------------------------------------------------------------------    FUNCIONES 
def comprobar_ollama():
    """
    Comprueba que Ollama está instalado y que su servidor responde.
    Devuelve True si todo está bien y False en caso contrario.
    """
    # 1. ¿Está instalado? Buscamos el comando 'ollama' en el sistema.
    if shutil.which("ollama") is None:
        print("Ollama no está instalado.")
        print("Es necesario instalarlo desde: https://ollama.com/download")
        return False
    # print("Bienvenido al  Conector Ollama-Python-IA")
    print("\033[1;34mBienvenido al Conector Ollama-Python-IA\033[0m")
    # print("Ollama está instalado.")
    print("\033[1;92mOllama está instalado.\033[0m")

    # 2. ¿Funciona el servidor? Intentamos conectar con él.
    try:
        Client().list()
    except Exception as error:
        print(f"El servidor de Ollama no responde: {error}")
        print("Inícielo abriendo la aplicación Ollama o ejecutando "
              "'ollama serve' en una consola (Terminal, CMD).")
        return False
    print("El servidor de Ollama está funcionando.")
    return True
# ----------------------------------------------------------------------------------    
def obtener_modelos():
    """Devuelve la lista con los nombres de los modelos instalados."""
    respuesta = Client().list()
    return [modelo.model for modelo in respuesta.models]

# ----------------------------------------------------------------------------------    
def seleccionar_modelo(modelos):
    """Muestra los modelos instalados y destaca los recomendados."""

    print("\033[1;92m\nModelos instalados en Ollama:\033[0m")

    for numero, nombre in enumerate(modelos, start=1):

        if nombre in MODELOS_RECOMENDADOS:
            print(f"\033[1;93m{numero}. {nombre} 👍 Recomendado\033[0m")
        else:
            print(f"{numero}. {nombre}")

    while True:
        entrada = input(f"Seleccione un modelo (1-{len(modelos)}): ").strip()

        if entrada.isdigit() and 1 <= int(entrada) <= len(modelos):
            return modelos[int(entrada) - 1]

        print("Opción no válida.")

# ----------------------------------------------------------------------------------    
def pedir_temperatura():
    """Pide la temperatura hasta que sea un número entre 0.0 y 2.0."""
    while True:
        entrada = input("Temperatura (0.0 - 2.0): ").strip()
        try:
            valor = float(entrada.replace(",", "."))   # admite 0,7 y 0.7
        except ValueError:
            print("Error: debe escribir un número.")
            continue
        if 0.0 <= valor <= 2.0:
            return valor
        print("Error: el valor debe estar entre 0.0 y 2.0.")
        
# ----------------------------------------------------------------------------------    
def mostrar_configuracion(configuracion):
    """Muestra la configuración actual."""
    print("\n--- CONFIGURACIÓN ---")
    print(f"Modelo:        {configuracion['modelo']}")
    print(f"Temperatura:   {configuracion['temperatura']}")
    print(f"System Prompt: {configuracion['system_prompt']}")
    print(f"User Prompt:   {configuracion['user_prompt']}")
    print(f"num_ctx:       {NUM_CTX}")

# ----------------------------------------------------------------------------------    
def read_file():
    """Lee texto.txt. Si no existe, devuelve cadena vacía (sin contexto)."""
    try:
        # with open('./texto.txt', 'r', encoding='utf-8') as f:
        with open('texto.txt', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print("No se ha encontrado texto.txt. Se continuará sin contexto.")
        return ""
# ----------------------------------------------------------------------------------    

def ollama_chat(system_prompt, user_prompt, temperature, context, modelo):
    """Envía la consulta al modelo y devuelve el texto (None si hay error)."""
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt + context},
    ]

    try:
        client = Client()
        response = client.chat(
            model=modelo,
            messages=messages,
            options={
                "temperature": temperature,
                "num_ctx": NUM_CTX
            }
        )
        return response.message.content
    except ResponseError as error:
        print(f"Error de Ollama: {error}")      # p. ej. modelo inexistente
    except ConnectionError:
        print("Error de conexión: el servidor de Ollama no responde.")
    except Exception as error:
        print(f"Error inesperado: {error}")        
    return None
# ----------------------------------------------------------------------------------    

def pipeline(configuracion, contexto):
    """Pregunta -> modelo -> comprobación -> mostrar respuesta."""
    print(f"\nUser Prompt configurado: {configuracion['user_prompt']}")
    # pregunta = input("Escriba una pregunta (Enter = User Prompt): ").strip()
    pregunta = input("\nIntroduzca su consulta (Enter para utilizar el prompt predeterminado): ").strip()

    # Pregunta propia o User Prompt configurado (si se deja vacía).
    if pregunta == "":
        pregunta = configuracion["user_prompt"]

    # El contexto del fichero (si existe) va al final, claramente separado.
    texto_contexto = ""
    if contexto != "":
        texto_contexto = "\n\nCONTEXTO:\n" + contexto

    print("Consultando al modelo...")
    respuesta = ollama_chat(configuracion["system_prompt"],
                            pregunta,
                            configuracion["temperatura"],
                            texto_contexto,
                            configuracion["modelo"])

    # Una respuesta es SATISFACTORIA si es una cadena de texto no vacía.
    # Es NO SATISFACTORIA si es None (error), otro tipo de dato o texto vacío.
        
    if isinstance(respuesta, str) and respuesta.strip():
        print("\nRESPUESTA:\n" + respuesta)
        # Respuesta satisfactoria: cadena de texto no vacía.
        print("\nEstado: RESPUESTA SATISFACTORIA")
    else:
        # Respuesta no satisfactoria: error, None o texto vacío.
        print("\nEstado: RESPUESTA NO SATISFACTORIA")
        
    # Comprobar si contexto funciona:
    # Escriba una pregunta (Enter = usar el User Prompt): dame el numero secreto del contexto
    # El número secreto es: ABC1234

# ----------------------------------------------------------------------------------    
def recomendar_modelos():
    """Muestra modelos recomendados para ordenadores con pocos recursos."""

    print("\033[1;93m\nMODELOS RECOMENDADOS PARA POCOS RECURSOS\033[0m")

    for modelo in MODELOS_RECOMENDADOS:
        print(f"👉 {modelo}")

    print("\nRecomendación: qwen2.5:1.5b")

    return MODELOS_RECOMENDADOS

# ----------------------------------------------------------------------------------
def main():
    if not comprobar_ollama():
        sys.exit()
    print(f"Temperatura inicial: {TEMPERATURA_INICIAL} "
          "(se puede cambiar desde el menú, opción 6).")
    print("\033[31mRecuerde: el tiempo de carga de un modelo en local depende de la potencia de su ordenador.\033[0m")
    
    modelos = obtener_modelos()
    if len(modelos) == 0:
        print("No hay modelos instalados. Descargue uno con Ollama, "
              "por ejemplo: ollama pull qwen2.5:1.5b. "
              "También puede usar la Terminal.")
        sys.exit()

    configuracion = {
        "modelo": seleccionar_modelo(modelos),
        "temperatura": TEMPERATURA_INICIAL,
        "system_prompt": "Eres un asistente útil. Responde siempre en español, de forma clara y breve.",
        "user_prompt": "Explica brevemente qué es Python en tres frases.",
    }
    contexto = read_file()
    
    # Destacamos si usamos CONTEXTO
    if contexto.strip():
        print("\033[1;92mSe está utilizando el contexto del archivo texto.txt.\033[0m")
    else:
        print("\033[1;93mNo se está utilizando contexto.\033[0m")


    while True:
        print("\033[1;93m\n=================================")
        print("       ASISTENTE LOCAL IA")
        print("=================================\033[0m")
        
        print(f"Modelo seleccionado: {configuracion['modelo']}")
        print(f"Temperatura: {configuracion['temperatura']}\n")
        print("1. Enviar pregunta al modelo.")
        print("2. Mostrar configuración.")
        print("3. Modificar System Prompt.")
        print("4. Modificar User Prompt.")
        print("5. Cambiar modelo.")
        print("6. Cambiar temperatura.")
        print("7. Modelos Recomendados.")
        print("0. Salir.")
        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":
            pipeline(configuracion, contexto)
        elif opcion == "2":
            mostrar_configuracion(configuracion)
        elif opcion == "3":
            nuevo = input("Nuevo System Prompt: ").strip()
            if nuevo != "":
                configuracion["system_prompt"] = nuevo
        elif opcion == "4":
            nuevo = input("Nuevo User Prompt: ").strip()
            if nuevo != "":
                configuracion["user_prompt"] = nuevo
        elif opcion == "5":
            modelos = obtener_modelos()     # se vuelve a consultar la lista
            if len(modelos) > 0:
                configuracion["modelo"] = seleccionar_modelo(modelos)
        elif opcion == "6":
            configuracion["temperatura"] = pedir_temperatura()

        elif opcion == "7":
            recomendar_modelos()

        elif opcion == "0":
            print("Hasta pronto.")
            break

        else:
            print("Opción no válida. Elija un número del 0 al 7.")
# ----------------------------------------------------------------------------------    

if __name__ == '__main__':
    main()

