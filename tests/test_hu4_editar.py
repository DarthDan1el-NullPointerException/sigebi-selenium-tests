import pytest

from helpers import texto_unico

DEFECTO_EDICION_NO_PERSISTE = pytest.mark.xfail(
    reason="Defecto conocido: al editar un recurso SIGEBI muestra que el cambio se guardó "
           "exitosamente, pero el catálogo sigue mostrando los datos anteriores "
           "(la edición no se persiste)",
    strict=False,
)


# ---------- HU4: Como administrador quiero editar un recurso ----------

@DEFECTO_EDICION_NO_PERSISTE
def test_hu4_editar_camino_feliz(recursos, recurso, limpieza):
    """Cambiar título y autor con datos válidos -> se ven los cambios en el catálogo."""
    nuevo_titulo = texto_unico("Libro Editado")
    limpieza.append(nuevo_titulo)

    recursos.editar(recurso.titulo, titulo=nuevo_titulo, autor="Autor Editado")

    assert recursos.existe(nuevo_titulo)
    assert not recursos.existe(recurso.titulo)
    assert recursos.valores_fila(nuevo_titulo)["autor"] == "Autor Editado"


def test_hu4_editar_negativa_titulo_vacio(recursos, recurso):
    """Título vacío -> no se guarda y el recurso conserva su título original."""
    recursos.editar(recurso.titulo, titulo="")

    assert recursos.en_pagina("Editar")        # sigue en el formulario
    assert recursos.existe(recurso.titulo)     # el original no cambió


def test_hu4_editar_limites_cantidad_total_cero_rechazada(recursos, recurso):
    """Límite inferior: Cantidad Total debe ser al menos 1; con 0 no se guarda."""
    recursos.editar(recurso.titulo, cantidad_total=0)

    assert recursos.en_pagina("Editar")
    assert recursos.valores_fila(recurso.titulo)["total"] == str(recurso.cantidad)


@DEFECTO_EDICION_NO_PERSISTE
def test_hu4_editar_limites_minimo_total_y_disponible_en_uno(recursos, recurso):
    """Límite mínimo válido: Total = 1 y Disponible = 1 deberían guardarse."""
    recursos.editar(recurso.titulo, cantidad_total=1, cantidad_disponible=1)

    fila = recursos.valores_fila(recurso.titulo)
    assert fila["total"] == "1"
    assert fila["disponibles"] == "1"


@DEFECTO_EDICION_NO_PERSISTE
def test_hu4_editar_limites_disponibles_cero(recursos, recurso):
    """Límite inferior: Cantidad Disponible = 0 debería reflejarse en el catálogo."""
    recursos.editar(recurso.titulo, cantidad_disponible=0)

    assert recursos.valores_fila(recurso.titulo)["disponibles"] == "0"