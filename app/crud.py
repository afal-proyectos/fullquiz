import json
import os
from datetime import datetime


class Crud:
    def __init__(self):
        self.ruta_json = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "..", "info.json"
        )

    def _leer_json(self):
        try:
            with open(self.ruta_json, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
                if not isinstance(datos, list):
                    datos = []
        except (FileNotFoundError, json.JSONDecodeError):
            datos = []
        return datos

    def mostrar_registros(self):
        corto = {}
        largo = {}
        abierto_corto = {}
        abierto_largo = {}
        datos = self._leer_json()

        for registro in datos:
            if registro.get("tipo_cuestionario") == 13:
                corto[len(corto) + 1] = registro
            elif registro.get("tipo_cuestionario") == 26:
                largo[len(largo) + 1] = registro
            elif registro.get("tipo_cuestionario") == 6:
                abierto_corto[len(abierto_corto) + 1] = registro
            elif registro.get("tipo_cuestionario") == 12:
                abierto_largo[len(abierto_largo) + 1] = registro

        return [corto, largo, abierto_corto, abierto_largo]

    def guardar_puntaje_json(self, info: list):
        fecha = datetime.now().strftime("%d-%m-%Y %H:%M")
        registro = {
            "nombre": info[0],
            "tipo_cuestionario": info[1],
            "puntos": info[2],
            "nota": info[3],
            "fecha": fecha,
        }
        datos = self._leer_json()

        datos.append(registro)

        # Guardar de nuevo
        with open(self.ruta_json, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
