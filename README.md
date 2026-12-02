# Proyecto Final - Automation Testing

Framework de testing automatizado de pruebas en Python combinando **pruebas de interfaz (UI)** con Selenium WebDriver y **pruebas de API** con Requests, ejecutadas con Pytest.

Alumna: Malena Rodriguez Barrio

## Propósito del proyecto

Automatizar la verificación de los flujos principales de un sitio de e-commerce y de una API REST, aplicando buenas prácticas de automatización:

- **Page Object Model (POM)** para separar la lógica de las pruebas de la interacción con cada página.
- **Datos de prueba externos** (CSV y JSON) y parametrización para ejecutar un mismo test con distintos datos.
- **Reportes HTML**, **capturas de pantalla automáticas** en las pruebas fallidas y **logging** de cada paso para facilitar la depuración.

Sitios utilizados:

- **UI:** [saucedemo.com](https://www.saucedemo.com/), sitio demo de e-commerce.
- **API:** [JSONPlaceholder](https://jsonplaceholder.typicode.com/), API REST pública.


## Tecnologías utilizadas

- **Python 3**
- **Pytest**
- **Selenium WebDriver**
- **Biblioteca Requests**
- **Git y GitHub**

## Estructura del proyecto

```
├── pages/                    
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/                   
│   ├── test_inventory.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   └── test_api.py
├── data/                     
│   ├── login.csv             
│   └── products.json         
├── utils/
│   ├── reader.py            
│   └── logger.py             
├── conftest.py               
├── pytest.ini                
├── requirements.txt          
└── README.md
```

Al ejecutar las pruebas se generan además:

```
├── reports/
│   ├── reporte.html          
│   └── screenshots/          
└── logs/                    
```

## Instalación de dependencias

Requisitos previos: **Python 3** y **Google Chrome** instalados.

1. Clonar el repositorio:

```bash
git clone https://github.com/rodriguez-malena/proyecto-final-automation-testing-malena-rodriguez-barrio.git
cd proyecto-final-automation-testing-malena-rodriguez-barrio
```

2. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución de las pruebas

Todos los comandos se ejecutan desde la carpeta raíz del proyecto.

**Todas las pruebas (UI + API):**

```bash
python -m pytest
```

**Un archivo en particular:**

```bash
python -m pytest tests/test_login.py
python -m pytest tests/test_api.py
```

**Un test en particular:**

```bash
python -m pytest tests/test_checkout.py::test_compra_completa
```


## Interpretación de los reportes

### Reporte HTML (`reports/reporte.html`)

Se genera en cada ejecución y se abre con cualquier navegador. Es un único archivo que incluye estilos e imágenes.

- **Resumen** (parte superior): cantidad total de pruebas y cuántas resultaron **Passed** (pasaron), **Failed** (fallaron), **Skipped** (omitidas) o con **Errors** (error fuera del test, por ejemplo en una fixture). Hacer clic en cada estado filtra la tabla.
- **Tabla de resultados**: una fila por prueba con su **resultado**, su **nombre** y su **duración**. Las pruebas parametrizadas muestran el caso entre corchetes, por ejemplo `test_login[usuario_bloqueado]` o `test_producto_en_carrito[Sauce Labs Backpack]`.
- **Detalle de cada prueba**: al desplegar una fila se ve el log de ese test. Si falló, se muestra además el error (qué `assert` falló y con qué valores) y, en las pruebas de UI, la **captura de pantalla** del momento del fallo.

### Capturas de pantalla (`reports/screenshots/`)

Cuando una prueba de UI falla se guarda automáticamente una captura con el nombre del test y la fecha y hora, por ejemplo:

```
test_login[usuario_bloqueado]_2026-12-02_14-20-18.png
```

### Logs (`logs/`)

Cada ejecución genera un archivo `ejecucion_<fecha>_<hora>.log` con el paso a paso de cada prueba:

```
14:18:01 | INFO    | ===== INICIO test_producto_en_carrito[Sauce Labs Backpack] =====
14:18:17 | INFO    | Navegador abierto
14:18:19 | INFO    | Login con usuario: 'standard_user'
14:18:19 | INFO    | Agregando producto: 'Sauce Labs Backpack'
14:18:20 | INFO    | Productos en el carrito: ['Sauce Labs Backpack']
14:18:20 | INFO    | RESULTADO test_producto_en_carrito[Sauce Labs Backpack]: PASSED
```


