import json
import re

# Definición del diccionario de categorías (se puede guardar/leer desde JSON)
DICCIONARIO_CATEGORIAS = {
    "laboral": [
        "contrato", "salario", "horas extra", "indemnizacion", "despido",
        "seguridad social", "pension", "prestacion social", "despido injustificado"
    ],
    "penal": [
        "delito", "homicidio", "hurto", "prision", "imputado", "condena",
        "fiscalia", "captura", "extincion de dominio", "medida aseguramiento"
    ],
    "familia": [
        "custodia", "divorcio", "alimentos", "union marital", "menor",
        "patria potestad", "adopcion", "violencia intrafamiliar", "pension alimenticia"
    ],
    "civil": [
        "contrato", "propiedad", "responsabilidad civil", "arrendamiento",
        "obligacion", "compraventa", "nulidad", "indemnizacion"
    ],
    "constitucional": [
        "tutela", "accion publica", "inconstitucional", "derechos fundamentales",
        "fallo tutela", "revision constitucional"
    ],
    "administrativo": [
        "contratacion estatal", "nulidad", "servicio publico", "acto administrativo",
        "licitacion", "responsabilidad extracontractual"
    ]
}

def limpiar_texto_simple(texto):
    """Limpieza básica para comparación: minúsculas, sin tildes, sin caracteres especiales."""
    texto = texto.lower()
    texto = re.sub(r'[áä]', 'a', texto)
    texto = re.sub(r'[éë]', 'e', texto)
    texto = re.sub(r'[íï]', 'i', texto)
    texto = re.sub(r'[óö]', 'o', texto)
    texto = re.sub(r'[úü]', 'u', texto)
    texto = re.sub(r'[^a-z\s]', '', texto)
    texto = re.sub(r'\s+', ' ', texto).strip()
    return texto

def clasificar_por_diccionario(texto, diccionario=None):
    """
    Clasifica un texto según el diccionario de categorías.
    Retorna la categoría con más coincidencias o un mensaje de revisión humana.
    """
    if diccionario is None:
        diccionario = DICCIONARIO_CATEGORIAS
    
    texto_limpio = limpiar_texto_simple(texto)
    puntajes = {}
    
    for categoria, palabras in diccionario.items():
        # Contar cuántas palabras clave aparecen en el texto
        coincidencias = sum(1 for p in palabras if p in texto_limpio)
        puntajes[categoria] = coincidencias
    
    max_puntaje = max(puntajes.values())
    if max_puntaje == 0:
        return "No determinada – revisión humana obligatoria"
    
    # Buscar todas las categorías con el puntaje máximo
    mejores = [cat for cat, score in puntajes.items() if score == max_puntaje]
    if len(mejores) == 1:
        return mejores[0]
    else:
        return f"Múltiples posibles: {', '.join(mejores)} – requiere validación de abogado"

def guardar_diccionario_json(archivo="diccionario_justia.json"):
    """Guarda el diccionario de categorías en un archivo JSON."""
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(DICCIONARIO_CATEGORIAS, f, indent=4, ensure_ascii=False)
    print(f"Diccionario guardado en {archivo}")

def cargar_diccionario_json(archivo="diccionario_justia.json"):
    """Carga el diccionario desde un archivo JSON."""
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Archivo {archivo} no encontrado. Se usará el diccionario por defecto.")
        return DICCIONARIO_CATEGORIAS

# Ejemplo rápido de uso
if __name__ == "__main__":
    guardar_diccionario_json()
    texto_prueba = "La empresa no pagó las horas extra ni las prestaciones sociales al trabajador despedido."
    print("Texto:", texto_prueba)
    print("Clasificación:", clasificar_por_diccionario(texto_prueba))