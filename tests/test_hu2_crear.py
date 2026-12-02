import pytest

from helpers import texto_unico


# ---------- HU2: Como administrador quiero crear un recurso ----------

def test_hu2_crear_camino_feliz(recursos, limpieza):
    """Datos válidos y completos -> el recurso aparece en el catálogo con la cantidad indicada."""
    titulo = texto_unico("Libro Selenium")
    limpieza.append(titulo)

    recursos.crear(titulo, texto_unico("Autor"), "Programacion", 3)

    assert recursos.existe(titulo)
    assert recursos.valores_fila(titulo)["total"] == "3"


@pytest.mark.xfail(
    reason="Defecto conocido: SIGEBI falla al guardar (error de EF Core) cuando se registra "
           "un recurso solo con los campos obligatorios, aunque el ISBN se indica como opcional",
    strict=False,  # si algún día se corrige, aparece como XPASS y no rompe nada
)
def test_hu2_crear_solo_campos_obligatorios(recursos, limpieza):
    """Solo Título, Autor y Cantidad -> debería guardarse (ISBN y portada son opcionales)."""
    titulo = texto_unico("Libro Minimo")
    limpieza.append(titulo)

    recursos.crear(titulo, texto_unico("Autor"), "Programacion", 2, completo=False)

    assert recursos.existe(titulo)


def test_hu2_crear_negativa_titulo_vacio(recursos, limpieza):
    """Título vacío -> el formulario no avanza y no se crea el recurso."""
    autor = texto_unico("Autor Sin Titulo")
    limpieza.append(autor)  # por si el sistema lo creara por error

    recursos.crear("", autor, "Programacion", 3)

    assert recursos.en_pagina("Crear")   # sigue en el formulario
    assert not recursos.existe(autor)    # no se creó nada


@pytest.mark.parametrize(
    "cantidad,debe_crearse",
    [(0, False), (-1, False), (1, True)],
    ids=["cantidad_0_rechazada", "cantidad_negativa_rechazada", "cantidad_1_minima_aceptada"],
)
def test_hu2_crear_limites_cantidad_total(recursos, limpieza, cantidad, debe_crearse):
    """Límite de cantidad total: el mínimo válido es 1."""
    titulo = texto_unico("Libro Limite")
    limpieza.append(titulo)

    recursos.crear(titulo, texto_unico("Autor"), "Programacion", cantidad)

    assert recursos.existe(titulo) == debe_crearse