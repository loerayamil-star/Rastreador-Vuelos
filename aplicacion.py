import tkinter as tk
from datetime import datetime, timezone
from tkinter import ttk

import requests

from obtener_vuelos import obtener_vuelos, procesar_vuelo

# === Ventana principal =======================================================

ventana = tk.Tk()
ventana.title("Radar de vuelos en tiempo real")
ventana.geometry("860x600")


# === Tabla con scrollbar ======================================================

frame_tabla = tk.Frame(ventana)
frame_tabla.pack(fill="both", expand=True, padx=10, pady=10)

tabla = ttk.Treeview(
    frame_tabla,
    columns=("ICAO24", "Callsign", "Pais", "Altitud", "Velocidad", "Codigo Squawk"),
    show="headings",
)
tabla.heading("ICAO24", text="ICAO24")
tabla.heading("Callsign", text="Callsign")
tabla.heading("Pais", text="País")
tabla.heading("Altitud", text="Altitud (m)")
tabla.heading("Velocidad", text="Velocidad (km/h)")
tabla.heading("Codigo Squawk", text="Código Squawk")

tabla.column("ICAO24", width=100)
tabla.column("Callsign", width=160)
tabla.column("Pais", width=160)
tabla.column("Altitud", width=110)
tabla.column("Velocidad", width=130)
tabla.column("Codigo Squawk", width=120)

scroll = ttk.Scrollbar(frame_tabla, orient="vertical", command=tabla.yview)
tabla.configure(yscrollcommand=scroll.set)
tabla.pack(side="left", fill="both", expand=True)
scroll.pack(side="right", fill="y")


# === Controles inferiores ====================================================

frame_inferior = tk.Frame(ventana)
frame_inferior.pack(pady=6)

etiqueta = tk.Label(frame_inferior, text="Presiona 'Actualizar' para cargar vuelos.")
etiqueta.pack(side="left", padx=12)


def actualizar_vuelos():
    boton.config(state="disabled")
    etiqueta.config(text="Actualizando...")
    ventana.update_idletasks()

    for fila in tabla.get_children():
        tabla.delete(fila)

    try:
        vuelos = obtener_vuelos()
        for estado in vuelos:
            vuelo = procesar_vuelo(estado)
            tabla.insert("", "end", values=(
                vuelo["icao24"],
                vuelo["callsign"],
                vuelo["pais"],
                vuelo["altitud"],
                vuelo["velocidad"],
                vuelo["codigo squawk"]
            ))
        hora = datetime.now(timezone.utc).astimezone().strftime("%H:%M:%S")
        etiqueta.config(text=f"{len(vuelos)} vuelos — última actualización: {hora}")

    except requests.exceptions.RequestException as error:
        etiqueta.config(text="Error de conexión con la API de vuelos. Intenta de nuevo.")
        print(f"Error de conexión: {error}")

    except KeyError as error:
        etiqueta.config(text="Error al procesar los datos del vuelo.")
        print(f"Error al procesar los datos del vuelo: {error}")

    finally:
        boton.config(state="normal")
        ventana.after(30000, actualizar_vuelos)


boton = tk.Button(frame_inferior, text="Actualizar vuelos", command=actualizar_vuelos)
boton.pack(side="left")


ventana.mainloop()
