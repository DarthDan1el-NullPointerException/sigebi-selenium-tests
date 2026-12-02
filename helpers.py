import uuid


def texto_unico(prefijo):
    """Devuelve un texto único (ej. 'Libro Selenium a3f9c1') para no chocar con datos existentes."""
    return f"{prefijo} {uuid.uuid4().hex[:6]}"


def isbn_unico():
    """Devuelve un ISBN de 13 dígitos distinto en cada llamada (por si la BD exige unicidad)."""
    return "978" + str(uuid.uuid4().int)[:10]