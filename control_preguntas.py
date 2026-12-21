import random

from preguntas.listas import Lista


class ControlPreguntas:
    def __init__(self, preguntas: Lista):
        self.todas_las_preguntas = preguntas

    def tipo_cuestionario(self, opcion: str):
        if opcion == "1":
            cuestionario = self.generar_cuestionario(False)
        if opcion == "2":
            cuestionario = self.generar_cuestionario_largo(True)

        return cuestionario

    def generar_cuestionario_largo(self, largo=True) -> list[dict]:
        rangos = [
            (1, 5),
            (6, 10),
            (11, 15),
            (16, 20),
            (21, 25),
            (26, 30),
            (31, 35),
            (36, 40),
            (41, 44),
            (46, 49),
            (51, 53),
            (54, 56),
            (57, 59),
        ]

        numeros = []
        for i, f in rangos:
            par = random.sample(range(i, f + 1), 2)
            numeros.extend(str(n) for n in par)

        cuestionario = self.elegir_preguntas(numeros, largo)

        return cuestionario

    def generar_cuestionario(self, largo=False) -> list[dict]:

        numeros = [
            str(random.randint(1, 5)),
            str(random.randint(6, 10)),
            str(random.randint(11, 15)),
            str(random.randint(16, 20)),
            str(random.randint(21, 25)),
            str(random.randint(26, 30)),
            str(random.randint(31, 35)),
            str(random.randint(36, 40)),
            str(random.randint(41, 44)),
            str(random.randint(46, 49)),
            str(random.randint(51, 53)),
            str(random.randint(54, 56)),
            str(random.randint(57, 59)),
        ]

        cuestionario = self.elegir_preguntas(numeros, largo)

        return cuestionario

    def elegir_preguntas(self, numeros: list[str], largo: bool) -> list[dict]:
        if largo:
            lista = self.todas_las_preguntas.lista_larga()
        else:
            lista = self.todas_las_preguntas.lista()
        ps = []

        for i in range(len(lista)):
            ps.append(lista[i][numeros[i]])

        return ps


if __name__ == "__main__":
    pass
