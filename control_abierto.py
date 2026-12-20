import random

from preguntas import listas


class ControlAbierto:
    "Genera cuestionarios de respuesta abierta (6 o 12 preguntas, 1 o 2 por paquete)"

    def __init__(self):
        self.paquetes = [
            self._preguntas_de(listas.s1),
            self._preguntas_de(listas.s2),
            self._preguntas_de(listas.s3),
            self._preguntas_de(listas.s4),
            self._preguntas_de(listas.s5),
            self._preguntas_de(listas.s6),
        ]

    def _preguntas_de(self, paquete: list[dict]) -> list[dict]:
        preguntas = []
        for grupo in paquete:
            for pregunta in grupo.values():
                preguntas.append(pregunta)
        return preguntas

    def generar_cuestionario(self, cantidad: int) -> list[dict]:
        por_paquete = cantidad // len(self.paquetes)
        cuestionario = []

        for paquete in self.paquetes:
            elegidas = random.sample(paquete, por_paquete)
            for pregunta in elegidas:
                cuestionario.append(
                    {
                        "p": pregunta["p"],
                        "respuesta_esperada": self._respuesta_esperada(pregunta),
                    }
                )

        random.shuffle(cuestionario)
        return cuestionario

    def _respuesta_esperada(self, pregunta: dict) -> str:
        correcta = pregunta["r"]
        texto = ""

        for linea in pregunta["a"].splitlines():
            limpia = linea.strip()
            if limpia.startswith(correcta + " -"):
                texto = limpia[len(correcta) + 1 :].strip(" -")
                break

        if texto == "":
            texto = f"Alternativa {correcta}"

        return f"Alternativa correcta: {texto}\nJustificación: {pregunta['m']}"


if __name__ == "__main__":
    control = ControlAbierto()
    for prueba in control.generar_cuestionario(6):
        print(prueba["p"])
        print(prueba["respuesta_esperada"])
        print("-" * 60)
