from selenium.common.exceptions import (
    ElementClickInterceptedException,
    TimeoutException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from helpers import isbn_unico


class RecursosPage:
    """Page Object del CRUD de Recursos (libros) de SIGEBI."""

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    # ------------------------------------------------------------------
    # Navegación
    # ------------------------------------------------------------------
    def abrir_catalogo(self):
        self.driver.get(f"{self.base_url}/Recursos")
        return self

    def abrir_formulario_crear(self):
        self.driver.get(f"{self.base_url}/Recursos/Crear")
        return self

    def en_pagina(self, fragmento):
        """True si la URL actual contiene el fragmento (ej. 'Crear' o 'Editar')."""
        return fragmento in self.driver.current_url

    # ------------------------------------------------------------------
    # Utilidades internas
    # ------------------------------------------------------------------
    @staticmethod
    def _fila_xpath(texto):
        """XPath de la fila de la tabla que tenga una celda con exactamente ese texto."""
        return f"//table//tbody//tr[td[normalize-space()='{texto}']]"

    def _hay_elementos(self, xpath):
        """Busca sin esperar el implicit wait (si no existe, responde al instante)."""
        self.driver.implicitly_wait(0)
        try:
            return len(self.driver.find_elements(By.XPATH, xpath)) > 0
        finally:
            self.driver.implicitly_wait(5)

    def _clic(self, elemento):
        """
        Hace clic de forma robusta: primero centra el elemento en pantalla
        (el footer fijo de SIGEBI tapa los botones que quedan abajo) y, si aun así
        algo lo intercepta, hace el clic por JavaScript.
        """
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", elemento
        )
        try:
            elemento.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", elemento)

    def _escribir(self, nombre, valor):
        campo = self.driver.find_element(By.NAME, nombre)
        campo.clear()
        campo.send_keys(str(valor))

    def _elegir(self, nombre, valor):
        Select(self.driver.find_element(By.NAME, nombre)).select_by_value(valor)

    def _enviar(self, texto_boton):
        """
        Envía el formulario. Si los datos son válidos, espera a que la página cambie
        (el botón queda 'obsoleto' al navegar) para no seguir antes de que SIGEBI
        termine de guardar. Si el navegador bloquea el envío por validación
        (campo requerido, mínimo, etc.), no espera nada.
        """
        boton = self.driver.find_element(
            By.XPATH, f"//button[@type='submit' and normalize-space()='{texto_boton}']"
        )
        formulario_valido = self.driver.execute_script(
            "return arguments[0].form.checkValidity();", boton
        )
        self._clic(boton)
        if formulario_valido:
            try:
                WebDriverWait(self.driver, 10).until(EC.staleness_of(boton))
            except TimeoutException:
                pass

    def _aceptar_confirmacion_si_existe(self):
        """Por si SIGEBI mostrara un confirm() al eliminar; si no hay, no hace nada."""
        try:
            WebDriverWait(self.driver, 1).until(EC.alert_is_present())
            self.driver.switch_to.alert.accept()
        except TimeoutException:
            pass

    def llenar_formulario(self, titulo=None, autor=None, categoria=None, estado=None,
                          cantidad_total=None, cantidad_disponible=None,
                          descripcion=None, isbn=None):
        """Llena solo los campos que se le pasen (los None se dejan como están)."""
        if titulo is not None:
            self._escribir("Titulo", titulo)
        if autor is not None:
            self._escribir("Autor", autor)
        if descripcion is not None:
            self._escribir("Descripcion", descripcion)
        if isbn is not None:
            self._escribir("ISBN", isbn)
        if categoria is not None:
            self._elegir("Categoria", categoria)
        if estado is not None:
            self._elegir("Estado", estado)
        if cantidad_total is not None:
            self._escribir("CantidadTotal", cantidad_total)
        if cantidad_disponible is not None:
            self._escribir("CantidadDisponible", cantidad_disponible)

    # ------------------------------------------------------------------
    # Acciones del CRUD
    # ------------------------------------------------------------------
    def crear(self, titulo, autor, categoria, cantidad_total, completo=True):
        """
        Abre el formulario, lo llena y lo envía.

        completo=True  -> llena también Descripción e ISBN (único). Es lo que necesita
                          SIGEBI hoy para poder guardar (defecto conocido, ver HU2).
        completo=False -> solo los campos obligatorios del formulario.
        """
        self.abrir_formulario_crear()
        self.llenar_formulario(titulo=titulo, autor=autor, categoria=categoria,
                               cantidad_total=cantidad_total)
        if completo:
            self.llenar_formulario(descripcion="Recurso creado por prueba automatizada",
                                   isbn=isbn_unico())
        self._enviar("Registrar")

    def existe(self, texto):
        """True si el catálogo tiene una fila con una celda igual a `texto` (título o autor)."""
        self.abrir_catalogo()
        return self._hay_elementos(self._fila_xpath(texto))

    def valores_fila(self, titulo):
        """Devuelve los datos de la fila de un recurso como diccionario."""
        self.abrir_catalogo()
        fila = self.driver.find_element(By.XPATH, self._fila_xpath(titulo))
        celdas = [c.text.strip() for c in fila.find_elements(By.TAG_NAME, "td")]
        return {
            "titulo": celdas[0],
            "autor": celdas[1],
            "categoria": celdas[2],
            "estado": celdas[3],
            "total": celdas[4],
            "disponibles": celdas[5],
        }

    def abrir_edicion(self, titulo_actual):
        """Hace clic en 'Editar' de la fila del recurso que tiene ese título."""
        self.abrir_catalogo()
        enlace = self.driver.find_element(
            By.XPATH, self._fila_xpath(titulo_actual) + "//a[contains(@href,'Editar')]"
        )
        self._clic(enlace)

    def editar(self, titulo_actual, **campos):
        """
        Abre la edición del recurso identificado por su título actual, cambia los
        campos indicados (titulo, autor, cantidad_total, etc.) y guarda.
        """
        self.abrir_edicion(titulo_actual)
        self.llenar_formulario(**campos)
        self._enviar("Guardar Cambios")

    def eliminar(self, titulo):
        """Elimina el recurso desde el botón de su fila en el catálogo."""
        self.abrir_catalogo()
        boton = self.driver.find_element(
            By.XPATH, self._fila_xpath(titulo) + "//button[contains(@class,'btn-danger-sigebi')]"
        )
        self._clic(boton)
        self._aceptar_confirmacion_si_existe()