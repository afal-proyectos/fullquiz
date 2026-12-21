import time
from decimal import ROUND_HALF_UP, Decimal


class Utilidades:
    def __init__(self):
        pass

    def avanzar(self):
        input("Presiona cualquier tecla para seguir [x] -> ")

    def esperar(self):
        time.sleep(0.5)

    def eleccion_doble(self) -> str:
        while True:
            elec = input("->").strip()
            if elec == "1" or elec == "2":
                return elec
            else:
                print("Debes elegir una opción válida")

    def calcular_notas(self, pts: int, total_preguntas: int) -> float:
        puntaje_corte = total_preguntas * 0.6
        if pts < puntaje_corte:
            nota = 1.0 + 3.0 * (pts / puntaje_corte)
        else:
            nota = 4.0 + 3.0 * (
                (pts - puntaje_corte) / (total_preguntas - puntaje_corte)
            )

        # Redondeo estándar a 1 decimal (evita fallos de float con .x5 como en 2.25 -> 2.3)
        resultado = float(
            Decimal(str(nota)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
        )
        return resultado

    def eleccion_triple(self) -> str:
        while True:
            elec = input("->").strip()
            if elec == "0" or elec == "1" or elec == "2":
                return elec
            else:
                print("Debes elegir una opción válida (0, 1 o 2)")
