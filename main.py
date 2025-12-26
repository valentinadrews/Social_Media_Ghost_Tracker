import json

def cargar_datos(archivo):
    try:
        with open(archivo, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def analizar_fantasmas(seguidores, visualizaciones):
    # Convertimos a 'sets' para usar lógica de conjuntos
    set_seguidores = set(seguidores)
    set_vistas = set(visualizaciones)
    
    # Buscamos quiénes están en vistas pero NO en seguidores
    fantasmas = set_vistas.difference(set_seguidores)
    return list(fantasmas)

# --- Bloque Principal ---
if __name__ == "__main__":
    # Datos de prueba (luego podrías cargarlos de un archivo real)
    seguidores_actuales = ["amigo1", "familiar2", "cele_iturra"]
    vistas_historias = ["amigo1", "cuenta_rara_99", "stalker_anonimo", "cele_iturra"]
    
    lista_fantasmas = analizar_fantasmas(seguidores_actuales, vistas_historias)
    
    print(f"Alerta de Sistema: Se detectaron {len(lista_fantasmas)} cuentas fantasma.")
    print(f"Usuarios sospechosos: {lista_fantasmas}")