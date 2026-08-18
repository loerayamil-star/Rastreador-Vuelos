# Rastreador de Vuelos en Tiempo Real — México

Aplicación de escritorio en Python que muestra en tiempo real los vuelos que sobrevuelan México, usando la API pública y gratuita de [OpenSky Network](https://opensky-network.org).

![Radar de vuelos en tiempo real](assets/radar-vuelos.png)

#### Manejo de errores de conexión con la API

La aplicación captura excepciones específicas (`ConnectionError`, `Timeout`, etc.) en vez de un `except` genérico, registra el error mediante `logging` y muestra un mensaje claro en la interfaz en lugar de fallar silenciosamente:

![Manejo de errores de conexión con la API](assets/error-conexion-api.png)

---

## Funcionalidades

- Obtiene vuelos en tiempo real sobre el espacio aéreo mexicano
- Muestra por cada vuelo:
  - Código ICAO24 (identificador único del avión)
  - Callsign (indicativo de vuelo)
  - País de origen
  - Altitud en metros
  - Velocidad en km/h
  - Código Squawk
- Actualización automática cada 30 segundos
- Barra de scroll para navegar entre todos los resultados
- Etiqueta de estado con hora de la última actualización

---

## Requisitos

- Python 3.x
- Librería `requests`

```bash
pip install requests
```

---

## Cómo ejecutar

```bash
python aplicacion.py
```

---

## Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3 | Lenguaje principal |
| Tkinter | Interfaz gráfica de escritorio |
| requests | Peticiones HTTP a la API |
| OpenSky Network API | Fuente de datos de vuelos (pública y gratuita, sin registro) |

---

## Estructura del proyecto

```
rastreador-vuelos/
├── aplicacion.py       # Interfaz gráfica y lógica principal
├── obtener_vuelos.py   # Conexión a la API y procesamiento de datos
├── requirements.txt
└── README.md
```

---

## Limitaciones conocidas

- **La UI se congela durante cada actualización**: la petición HTTP se ejecuta de forma síncrona en el hilo principal de Tkinter, por lo que la ventana deja de responder mientras espera la respuesta de la API (cada 30 segundos).
- **Valores hardcodeados**: la URL y el bounding box geográfico (`obtener_vuelos.py`) y el intervalo de actualización de 30 segundos (`aplicacion.py`) están fijos en el código, sin configuración externa.
- **Uso de `print()` en vez de `logging`**: los errores se reportan por consola sin niveles ni control de salida, poco adecuado para un entorno de producción.
- **Validación incompleta de campos de la API**: el país (`estado[2]`) no se valida contra `None`, y el código squawk (`estado[14]`) solo distingue `None` pero no cadena vacía (`""`), que la API también puede devolver.
- **Sin manejo de JSON inválido**: si la API responde con un cuerpo no-JSON (por ejemplo durante mantenimiento), `respuesta.json()` puede lanzar una excepción no controlada.
- **`IndexError` por datos malformados**: `procesar_vuelo()` accede a los campos del vuelo por índice posicional; si la API cambia su esquema o devuelve un arreglo más corto de lo esperado, se lanza `IndexError`, que no está cubierto por el manejo de excepciones actual.

---

## Nota

Proyecto educativo desarrollado como primer contacto con APIs externas en Python. Los datos provienen directamente de la API pública de OpenSky Network, que no requiere registro ni clave de acceso.
