import json

def cargar_datos(nombre_archivo):
    """
    Función: Abre un archivo y lee su contenido.
    Orden 'with': Asegura que el archivo se cierre solo al terminar.
    Orden 'json.load': Convierte el texto del archivo en una lista de Python.
    """
    try:
        with open(nombre_archivo, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: No encontré el archivo {nombre_archivo}")
        return []

def encontrar_fantasmas():
    # 1. Cargamos las listas desde los archivos
    seguidores = cargar_datos('followers.json')
    vistas = cargar_datos('story_views.json')

    # 2. Usamos Sets para comparar (lo que aprendimos recién)
    fantasmas = set(vistas).difference(set(seguidores))
    
    # 3. Guardamos el resultado en un nuevo archivo
    # 'w' significa 'write' (escribir)
    with open('ghosts_detected.json', 'w') as f:
        json.dump(list(fantasmas), f, indent=4)
    
    return fantasmas

if __name__ == "__main__":
    resultado = encontrar_fantasmas()
    print(f"Análisis completo. Se detectaron: {resultado}")
    print("El reporte ha sido guardado en 'ghosts_detected.json'")