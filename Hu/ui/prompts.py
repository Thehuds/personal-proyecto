import os
import json

def obtener_lore_desde_archivo(personaje):
    id_pj = personaje.lower().replace(" ", "")
    ruta_perfil = f"profiles/{id_pj}.json"
    ruta_config = f"configs/{id_pj}.json"
    
    # Cargar datos del personaje
    cuerpo_data = {}
    if os.path.exists(ruta_perfil):
        with open(ruta_perfil, 'r', encoding='utf-8') as f:
            cuerpo_data = json.load(f)

    config_data = {}
    if os.path.exists(ruta_config):
        with open(ruta_config, 'r', encoding='utf-8') as f:
            config_data = json.load(f)

    # Organizar las reglas
    reglas = "\n- ".join(config_data.get("reglas_de_oro", ["Sin reglas."]))
    formato = config_data.get("formato_obligatorio", "<u>_acción_</u>")

    # Crear el mensaje de instrucciones para la IA
    prompt_final = (
        f"### IDENTIDAD: {personaje.upper()} ###\n"
        f"REGLAS:\n{reglas.replace('{{char}}', personaje)}\n\n"
        f"FORMATO: {formato}\n\n"
        f"DATOS BIOGRÁFICOS:\n{json.dumps(cuerpo_data, indent=2, ensure_ascii=False)}\n\n"
        f"IMPORTANTE: Es enero de 2026. Jolyne no existe. No uses asteriscos."
    )

    saludo = cuerpo_data.get("saludo_inicial", "<u>_Te mira_</u>\n\nHola.")
    return prompt_final, saludo