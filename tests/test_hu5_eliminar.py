from helpers import texto_unico


# ---------- HU5: Como administrador quiero eliminar un recurso ----------
# Nota: SIGEBI elimina con un botón directo, sin ventana de confirmación,
# por eso no se prueba el escenario "cancelar".

def test_hu5_eliminar_camino_feliz(recursos, recurso):
    recursos.eliminar(recurso.titulo)

    assert not recursos.existe(recurso.titulo)


def test_hu5_eliminar_negativa_no_afecta_otros_recursos(recursos, recurso, limpieza):
    otro = texto_unico("Libro Otro")
    limpieza.append(otro)
    recursos.crear(otro, "Autor Otro", "Historia", 2)

    recursos.eliminar(recurso.titulo)

    assert not recursos.existe(recurso.titulo)
    assert recursos.existe(otro)   # el otro sigue ahí


def test_hu5_eliminar_limites_un_solo_ejemplar(recursos, limpieza):
    titulo = texto_unico("Libro Un Ejemplar")
    limpieza.append(titulo)
    recursos.crear(titulo, texto_unico("Autor"), "Ciencias", 1)

    recursos.eliminar(titulo)

    assert not recursos.existe(titulo)