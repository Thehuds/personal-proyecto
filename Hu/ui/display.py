import os

def cargar_avatar(nombre):
    # Buscamos en la carpeta Avatares (respetando la mayúscula)
    for ext in [".png", ".jpg", ".jpeg"]:
        ruta = f"Avatares/{nombre}{ext}"
        if os.path.exists(ruta):
            return ruta
    return None