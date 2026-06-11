# Rastreador de Vuelos en Tiempo Real — México

Aplicación de escritorio en Python que muestra en tiempo real los vuelos que sobrevuelan México, usando la API pública y gratuita de [OpenSky Network](https://opensky-network.org).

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

## Nota

Proyecto educativo desarrollado como primer contacto con APIs externas en Python. Los datos provienen directamente de la API pública de OpenSky Network, que no requiere registro ni clave de acceso.
