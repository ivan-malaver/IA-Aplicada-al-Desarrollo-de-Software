import re
import json
import spacy
from spacy.lang.es.stop_words import STOP_WORDS

nlp = spacy.load("es_core_news_sm")

def limpiar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r'[áä]', 'a', texto)
    texto = re.sub(r'[éë]', 'e', texto)
    texto = re.sub(r'[íï]', 'i', texto)
    texto = re.sub(r'[óö]', 'o', texto)
    texto = re.sub(r'[úü]', 'u', texto)
    texto = re.sub(r'[^a-z0-9\s]', ' ', texto)
    texto = re.sub(r'\s+', ' ', texto).strip()
    return texto

def preprocesar_corpus_estructurado(textos):
    corpus_estructurado = []
    for idx, texto in enumerate(textos, start=1):
        texto_limpio = limpiar_texto(texto)
        doc = nlp(texto_limpio)
        tokens_lemas = [
            token.lemma_ for token in doc
            if not token.is_stop and not token.is_punct and token.text.strip() != ''
        ]
        corpus_estructurado.append({
            "id": idx,
            "original": texto,
            "limpio": " ".join(tokens_lemas),
            "tokens_lemas": tokens_lemas
        })
    return corpus_estructurado

corpus_original = [
    "El trabajador tenía derecho al pago de horas extras según el código sustantivo del trabajo.",
    "La sentencia C-123 de 2021 declaró inconstitucional la norma que limitaba la pensión de sobrevivientes.",
    "La empresa fue sancionada por no afiliar al trabajador al sistema de seguridad social.",
    "El despido injustificado genera el derecho a una indemnización equivalente a los salarios pendientes.",
    "La fiscalía imputó cargos por hurto agravado al sindicado que fue capturado en flagrancia.",
    "La cuota de alimentos debe ser pagada mensualmente para cubrir las necesidades del menor.",
    "La compraventa de bien inmueble requiere escritura pública para su oponibilidad frente a terceros.",
    "La acción de tutela procede por la vulneración o amenaza de un derecho fundamental.",
    "La contratación estatal debe seguir principios de transparencia y selección objetiva."
    # ... (puedes agregar más hasta 50)
]

corpus_json = preprocesar_corpus_estructurado(corpus_original)

# RUTA MODIFICADA: Guarda el resultado en la carpeta outputs
with open("outputs/corpus_justia_limpio.json", "w", encoding="utf-8") as f:
    json.dump(corpus_json, f, indent=4, ensure_ascii=False)

print("✅ Éxito: Se generó 'outputs/corpus_justia_limpio.json'")