from preguntas.preguntas_s01 import preguntas_sumativa_01
from preguntas.preguntas_s02 import preguntas_sumativa_02
from preguntas.preguntas_s03 import preguntas_sumativa_03
from preguntas.preguntas_s04 import preguntas_sumativa_04
from preguntas.preguntas_s05 import preguntas_sumativa_05
from preguntas.preguntas_s06 import preguntas_sumativa_06

s1 = preguntas_sumativa_01()
s2 = preguntas_sumativa_02()
s3 = preguntas_sumativa_03()
s4 = preguntas_sumativa_04()
s5 = preguntas_sumativa_05()
s6 = preguntas_sumativa_06()


class Lista:
    "Une todas las preguntas existentes en una sola lista"

    def lista(self) -> list[dict]:
        "13 Pack de preguntas"

        return [
            s1[0],
            s1[1],
            s2[0],
            s2[1],
            s3[0],
            s3[1],
            s4[0],
            s4[1],
            s5[0],
            s5[1],
            s6[0],
            s6[1],
            s6[2],
        ]

    def lista_larga(self) -> list[dict]:
        "26 Pack de preguntas"
        return [
            s1[0],
            s1[0],
            s1[1],
            s1[1],
            s2[0],
            s2[0],
            s2[1],
            s2[1],
            s3[0],
            s3[0],
            s3[1],
            s3[1],
            s4[0],
            s4[0],
            s4[1],
            s4[1],
            s5[0],
            s5[0],
            s5[1],
            s5[1],
            s6[0],
            s6[0],
            s6[1],
            s6[1],
            s6[2],
            s6[2],
        ]


if __name__ == "__main__":
    prueba = Lista()
    todas = prueba.lista()
    print(todas[3]["20"]["p"])
