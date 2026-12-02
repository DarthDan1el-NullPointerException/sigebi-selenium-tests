from helpers import texto_unico


# ---------- HU3: Como administrador quiero consultar los recursos del catalogo ----------

def test_hu3_leer_camino_feliz(recursos, recurso):
    fila = recursos.valores_fila(recurso.titulo)

    assert fila["autor"] == recurso.autor
    assert fila["categoria"] == recurso.categoria
    assert fila["total"] == str(recurso.cantidad)
    assert fila["disponibles"] == str(recurso.cantidad)
    assert fila["estado"] == "Disponible"


def test_hu3_leer_negativa_recurso_inexistente(recursos):
    assert not recursos.existe(texto_unico("Libro Que No Existe"))


def test_hu3_leer_limites_un_solo_ejemplar(recursos, limpieza):
    titulo = texto_unico("Libro Un Ejemplar")
    limpieza.append(titulo)
    recursos.crear(titulo, texto_unico("Autor"), "Historia", 1)

    fila = recursos.valores_fila(titulo)

    assert fila["total"] == "1"
    assert fila["disponibles"] == "1"