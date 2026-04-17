import unicodedata

def eliminar_tildes(texto):

    """
    Normaliza un texto eliminando tildes y caracteres especiales.

    Este método realiza tres procesos:
    1. Elimina espacios en blanco al inicio y final del texto.
    2. Convierte todo el texto a minúsculas.
    3. Remueve acentos (tildes) usando normalización Unicode.

    Parámetros:
        texto (str): Cadena de texto que se desea normalizar.

    Retorna:
        str: Texto limpio, en minúsculas y sin tildes.

    Ejemplo:
        eliminar_tildes("Canción")
        'cancion'
    """

    texto = texto.strip().lower()
    return ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )
