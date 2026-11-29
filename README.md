# Automatización QA - Sauce Demo

## Propósito

Proyecto de automatización de pruebas sobre el sitio demo [saucedemo.com](https://www.saucedemo.com/).
Incluye pruebas de **interfaz web (UI)**, pruebas de **API** y escenarios **BDD**, con reportes HTML,
capturas de pantalla cuando un test falla y registros (logs) de cada ejecución.

## Tecnologías

- Python
- Selenium WebDriver
- Pytest (con pytest-html, pytest-check y pytest-rerunfailures)
- Requests (pruebas de API)
- Behave (BDD)
- Git y GitHub Actions

## Estructura del proyecto

```
├── conftest.py          # Fixtures de pytest y capturas de pantalla al fallar
├── pytest.ini           # Configuración de pytest y del reporte
├── requirements.txt     # Dependencias
├── pages/               # Page Objects (una clase por página)
├── tests/               # Pruebas de UI y de API
├── features/            # Escenarios BDD (Behave)
├── data/                # Datos de prueba (users.csv y products.json)
├── utils/               # Lectura de datos, logger y creación del navegador
└── .github/workflows/   # Integración continua (opcional)
```

- **pages/**: cada clase representa una página (login, inventario, carrito) y contiene sus acciones.
- **tests/**: solo tienen la lógica de la prueba y las validaciones. No buscan elementos directamente.
- **data/**: los datos de prueba se leen desde archivos externos (CSV y JSON).

## Instalación

1. Crear y activar un entorno virtual:

   ```
   python -m venv venv
   venv\Scripts\activate
   ```

   En Linux o macOS: `source venv/bin/activate`

2. Instalar las dependencias:

   ```
   python -m pip install -r requirements.txt
   ```

Se necesita tener instalado Google Chrome.

## Cómo ejecutar las pruebas

```
python -m pytest
```

Otras opciones:

| Comando | Qué hace |
|---|---|
| `python -m pytest tests/test_login.py` | Corre un solo archivo |
| `python -m pytest --browser firefox` | Usa Firefox en lugar de Chrome |
| `behave` | Corre los escenarios BDD |

Por defecto el navegador se ejecuta sin ventana visible. Para verlo:
`$env:HEADLESS="false"; python -m pytest` (PowerShell).

### Pruebas de API

Usan [reqres.in](https://reqres.in), que requiere una API key gratuita. Se crea en
https://reqres.in/signup y se carga como variable de entorno antes de correr los tests:

```
$env:REQRES_API_KEY="tu_api_key"        # PowerShell
export REQRES_API_KEY="tu_api_key"      # Linux / macOS
```

Si la variable no está definida, los tests de API se saltean (aparecen como *skipped*).
La key no se guarda en el código para no subirla al repositorio.

## Casos de prueba

| Tipo | Caso |
|---|---|
| UI | Login exitoso con `standard_user` |
| UI (negativo) | Login inválido: muestra el mensaje de error |
| UI | Logout: vuelve a la página de login |
| UI | Inventario: productos, nombre y precio del primero, menú y filtro |
| UI | Ordenar productos por precio de menor a mayor |
| UI | Agregar un producto al carrito y verificar nombre y precio |
| UI | Agregar varios productos y verificar el carrito |
| API | GET, POST y DELETE de usuarios |
| API (error) | GET de un usuario inexistente (404) |
| BDD | Login exitoso e inválido con distintas credenciales |

## Cómo interpretar los reportes

**Reporte HTML — `reports/report.html`** (abrirlo en el navegador)

- Arriba muestra el resumen: cuántos tests pasaron (*Passed*), fallaron (*Failed*) o se saltearon (*Skipped*).
- La tabla lista cada test con su resultado y su duración.
- Al hacer clic en un test fallido se ve el error y la captura de pantalla del momento del fallo.
- *Rerun* significa que el test falló y se reintentó automáticamente.

**Capturas — `reports/screenshots/`**

Se guardan solo cuando un test de UI falla. El nombre incluye fecha, hora y nombre del test,
por ejemplo: `20261129_021530_test_login[admin].png`.

**Logs — `logs/`**

Se crea un archivo por ejecución con los pasos de cada test. Las líneas `INFO` muestran el avance
y las líneas `ERROR` muestran en qué paso falló una prueba.

## Integración continua (opcional)

El archivo `.github/workflows/tests.yml` ejecuta las pruebas en cada push a `main` y guarda
los reportes como artefacto. Para los tests de API hay que cargar el secret `REQRES_API_KEY`
en GitHub (Settings > Secrets and variables > Actions).
