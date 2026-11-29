# Automatizacion QA - Sauce Demo

## Proposito del proyecto
Proyecto de automatizacion de pruebas para el sitio demo https://www.saucedemo.com/.
Cubre pruebas de **interfaz web (UI)**, pruebas de **API** y escenarios **BDD**, con
reportes HTML, capturas de pantalla automaticas ante fallos y logs de cada ejecucion.

## Tecnologias usadas
- Python
- Selenium WebDriver
- Pytest (+ pytest-html, pytest-check, pytest-rerunfailures)
- Behave (BDD)
- Requests (tests de API)
- Git / GitHub Actions (opcional)

## Estructura del proyecto

```
├── conftest.py              # fixtures (driver, base_url, headers) + screenshots al fallar
├── pytest.ini               # configuracion de pytest y del reporte HTML
├── requirements.txt         # dependencias
├── pages/                   # Page Objects: login_page, inventory_page, cart_page
├── tests/                   # test_login, test_inventory, test_cart, test_api
├── features/                # BDD con Behave (login.feature + steps)
├── data/                    # datos de prueba: users.csv, products.json
├── utils/                   # reader (CSV/JSON), logger, driver_factory
└── .github/workflows/       # CI con GitHub Actions (opcional)
```

- **pages/**: cada clase representa una pagina y expone acciones (`login`, `agregar_producto`, etc.).
- **tests/**: solo contienen la logica de la prueba y las assertions; no buscan elementos directamente.
- **data/**: los datos de prueba se leen desde archivos externos (CSV y JSON).

## Como instalar las dependencias

```
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux / macOS
pip install -r requirements.txt
```

## Como ejecutar las pruebas

```
pytest                       # UI + API (Chrome headless por defecto)
pytest --browser firefox     # usando Firefox
pytest tests/test_login.py   # un solo archivo
behave                       # escenarios BDD
```

Para ver el navegador mientras corre (sin headless):
`HEADLESS=false pytest` (en PowerShell: `$env:HEADLESS="false"; pytest`).

### Tests de API
Usan https://reqres.in y requieren una API key en la variable de entorno `REQRES_API_KEY`.
Si no esta definida, esos tests se saltean (aparecen como *skipped* en el reporte).

```
$env:REQRES_API_KEY="tu_key"     # PowerShell
export REQRES_API_KEY="tu_key"   # Linux / macOS
```

## Casos de prueba

| Tipo | Caso |
|---|---|
| UI | Login exitoso (`standard_user`) |
| UI (negativo) | Login invalido: usuarios `admin` y `lucila` muestran el mensaje de error |
| UI | Logout: el usuario vuelve a la pagina de login |
| UI | Inventario: cantidad de productos, nombre/precio del primer producto, menu y filtro visibles |
| UI | Ordenar productos por precio de menor a mayor |
| UI | Agregar un producto al carrito y verificar nombre y precio contra `products.json` |
| UI | Agregar varios productos (Onesie y Bike Light) y verificar el carrito |
| API | GET de usuario (200), POST de usuario (201), DELETE de usuario (204) |
| API (error) | GET de usuario inexistente (404) |
| BDD | Login exitoso y login invalido con distintas credenciales (Scenario Outline) |

## Como interpretar los reportes generados

**Reporte HTML (`reports/report.html`)** — abrirlo en el navegador.
- Arriba se ve el resumen: cantidad de tests ejecutados y cuantos fueron *Passed*, *Failed*, *Skipped*, etc.
- La tabla lista cada test con su **resultado** (Passed / Failed / Skipped / Rerun), su **duracion** y su nombre.
- Al expandir una fila (clic en el test) se ve el detalle: el traceback del error si fallo y,
  en los tests de UI fallidos, la **captura de pantalla** del momento del fallo.
- Un test *Skipped* en `test_api.py` significa que falta definir `REQRES_API_KEY`.
- *Rerun* indica que el test fallo y se reintento automaticamente (hasta 2 veces).

**Capturas de pantalla (`reports/screenshots/`)** — se guardan solo cuando un test falla.
El nombre incluye fecha, hora y nombre del test, por ejemplo:
`20261129_021530_test_login[admin].png`.

**Logs (`logs/log_<fecha>_<hora>.log`)** — un archivo por ejecucion con los pasos clave de cada
test. Los niveles `INFO` muestran el avance y `ERROR` incluye el traceback cuando algo falla,
lo que ayuda a ubicar en que paso se produjo el problema.

## Integracion continua (opcional)
El workflow `.github/workflows/tests.yml` ejecuta las pruebas en cada push a `main` y guarda
la carpeta `reports/` como artefacto. Para los tests de API hay que cargar el secret
`REQRES_API_KEY` en GitHub (Settings > Secrets and variables > Actions).
