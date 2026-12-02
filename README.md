# SIGEBI: Pruebas automatizadas con Selenium

Tarea 4 (Pruebas Automatizadas con Selenium). Proyecto individual.

Pruebas automatizadas con **Selenium WebDriver (Python)** sobre **SIGEBI**, Sistema de Gestión de Bibliotecas Institucional (.NET 9, ASP.NET Core MVC). Se automatizan el inicio de sesión y el CRUD de Recursos, cubriendo camino feliz, pruebas negativas y pruebas de límites.

## Enlaces
- Tablero de historias de usuario (Azure DevOps): PEGA_AQUI_EL_LINK
- Video demostrativo (YouTube): PEGA_AQUI_EL_LINK

## Tecnologías
- Python 3 y Selenium WebDriver (sin Selenium IDE)
- pytest y pytest-html (ejecución y reporte HTML con capturas)
- Patrón Page Object

## Requisitos
- Python 3.10 o superior
- Google Chrome (Selenium descarga el driver automáticamente)
- SIGEBI corriendo localmente (API, Web y SQL Server) con un usuario administrador de prueba

## Configuración
1. Crear y activar el entorno virtual:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
2. Instalar dependencias:
   ```
   pip install -r requirements.txt
   ```
3. Ajustar `config.py` (ruta de login y correo del administrador de prueba) y la URL base de SIGEBI.Web en `conftest.py` (`BASE_URL`, por defecto `http://localhost:5227`).

## Ejecución
Todas las pruebas:
```
python -m pytest
```
Una historia específica:
```
python -m pytest tests/test_hu1_login.py
```
El reporte se genera en `reports/report.html` y las capturas de cada escenario en `screenshots/`.

## Estructura
```
conftest.py            Driver de Chrome, URL base y captura automática por prueba
config.py              Configuración (ruta de login, usuario de prueba)
helpers.py             Datos únicos para las pruebas
pages/                 Page Objects (login y recursos)
tests/                 Pruebas por historia de usuario (HU1 a HU5)
screenshots/           Capturas automáticas de cada escenario
reports/report.html    Reporte de ejecución
```

## Historias de usuario y pruebas

| Historia | Archivo | Camino feliz | Negativa | Límites |
|----------|---------|--------------|----------|---------|
| HU1 Iniciar sesión | `test_hu1_login.py` | Credenciales válidas | Contraseña incorrecta, correo no registrado | Correo de 1 carácter, correo muy largo, contraseña vacía |
| HU2 Crear recurso | `test_hu2_crear.py` | Datos completos | Título vacío | Cantidad 0, -1 y 1 |
| HU3 Consultar catálogo | `test_hu3_leer.py` | Datos correctos en la tabla | Recurso inexistente | Recurso de 1 ejemplar |
| HU4 Editar recurso | `test_hu4_editar.py` | Cambiar título y autor | Título vacío | Total 0, mínimos en 1, disponible 0 |
| HU5 Eliminar recurso | `test_hu5_eliminar.py` | Eliminar y desaparece | No afecta a otros recursos | Eliminar recurso de 1 ejemplar |

## Defectos conocidos de SIGEBI (marcados `xfail`)
Las pruebas encontraron defectos reales en la aplicación. Se marcaron como `xfail` (fallo esperado) para que queden documentados en el reporte y no se oculten:
1. **Contraseña:** SIGEBI acepta cualquier contraseña (la validación se deshabilitó temporalmente).
2. **Registro:** falla al guardar un recurso solo con los campos obligatorios, aunque el ISBN se indica como opcional.
3. **Edición:** SIGEBI informa que el cambio se guardó, pero el catálogo no refleja los cambios (afecta 3 pruebas de HU4).