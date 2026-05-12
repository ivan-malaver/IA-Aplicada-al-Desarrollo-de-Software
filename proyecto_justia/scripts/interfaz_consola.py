import json
import re
import spacy
from spacy.lang.es.stop_words import STOP_WORDS

nlp = spacy.load("es_core_news_sm")

def cargar_diccionario(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)

def lematizar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r'[áä]', 'a', texto)
    texto = re.sub(r'[éë]', 'e', texto)
    texto = re.sub(r'[íï]', 'i', texto)
    texto = re.sub(r'[óö]', 'o', texto)
    texto = re.sub(r'[úü]', 'u', texto)
    texto = re.sub(r'[^a-z0-9\s]', ' ', texto)
    doc = nlp(texto)
    lemas = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct and token.text.strip() != '']
    return lemas

def clasificar_con_empates(texto, diccionario):
    lemas_texto = lematizar_texto(texto)
    texto_lema_str = " ".join(lemas_texto)
    puntajes = {}
    for categoria, palabras in diccionario.items():
        coincidencias = 0
        for p in palabras:
            if " " in p:
                if p in texto_lema_str:
                    coincidencias += 1
            else:
                if p in lemas_texto:
                    coincidencias += 1
        puntajes[categoria] = coincidencias
    max_puntaje = max(puntajes.values())
    if max_puntaje == 0:
        return "No determinada – revisión humana obligatoria"
    mejores = [cat for cat, p in puntajes.items() if p == max_puntaje]
    if len(mejores) == 1:
        return mejores[0]
    else:
        return f"Múltiples posibles: {', '.join(mejores)} – se requiere validación de abogado"

def mostrar_menu():
    print("\n=== SISTEMA JUSTIA - CONSULTORIO VIRTUAL ===")
    print("1. Hacer una pregunta legal")
    print("2. Cargar un documento (simulado)")
    print("3. Clasificar un caso")
    print("4. Salir")

def responder_pregunta(pregunta):
    return f"[ASISTENTE] Su pregunta ha sido recibida. Un abogado revisará su caso. (Consulta: {pregunta[:80]}...)"

def cargar_documento():
    nombre = input("Nombre del archivo (simulado): ")
    return f"Documento '{nombre}' recibido. En una versión real se extraería texto mediante OCR y NLP."

def clasificar_caso(diccionario):
    texto = input("Ingrese el resumen del caso: ")
    categoria = clasificar_con_empates(texto, diccionario)
    return f"Clasificación sugerida: {categoria}.\n⚠️ Esta información es orientativa y debe ser validada por un abogado."

def main():
    # RUTA MODIFICADA: Carga el diccionario desde la carpeta data
    try:
        diccionario = cargar_diccionario("data/diccionario_justia.json")
    except FileNotFoundError:
        print("❌ Error: No se encontró 'data/diccionario_justia.json'.")
        return

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            pregunta = input("Escriba su pregunta legal: ")
            print(responder_pregunta(pregunta))
        elif opcion == "2":
            print(cargar_documento())
        elif opcion == "3":
            print(clasificar_caso(diccionario))
        elif opcion == "4":
            print("Gracias por usar JustIA. Recuerde que la justicia requiere acompañamiento humano.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    main()