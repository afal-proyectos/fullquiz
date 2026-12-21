from vista_utils import Utilidades


class VistaConsola:
    def __init__(
        self,
    ):
        self.utilidades = Utilidades()
        self.nombre: str | None = None
        self.tipo_cuestionario: str | None = None

    def inicio(self):
        self.utilidades.avanzar()
        print(" ")
        print("Hola ¿Qué quieres Hacer? ")
        print("1 - Estudiar \n2 - Ver Tus puntuaciones\n\n0 - Cerrar el programa")
        op = self.utilidades.eleccion_triple()
        self.utilidades.esperar()
        if op == "1":
            print("¡Animo!")
            return "estudiar"
        elif op == "2":
            return "puntajes"
        else:
            return "salir"

    def ver_puntajes(self, datos):
        corto, largo, abierto_corto, abierto_largo = datos
        print(" ")
        self.utilidades.esperar()
        hay_datos = False

        for titulo, registros in (
            ("CUESTIONARIOS CORTOS (13 PREGUNTAS)", corto),
            ("CUESTIONARIOS LARGOS (26 PREGUNTAS)", largo),
            ("CUESTIONARIOS ABIERTOS CORTOS (6 PREGUNTAS)", abierto_corto),
            ("CUESTIONARIOS ABIERTOS LARGOS (12 PREGUNTAS)", abierto_largo),
        ):
            if not registros:
                continue
            hay_datos = True
            print(f"\n--- {titulo} ---")
            print(
                f"{'FECHA':<20}|{'NOMBRE':<20} |{'TIPO':<4}| {'PUNTOS':<10} | {'NOTA':>4}"
            )
            print("-" * 80)
            for registro in registros.values():
                print(
                    f"|{registro.get('fecha', '')!s:<20}"
                    f"|{registro.get('nombre', '')!s:<20} "
                    f"|{registro.get('tipo_cuestionario', '')!s:<4}"
                    f"| {registro.get('puntos', '')!s:<10} "
                    f"| {registro.get('nota', '')!s:>4}"
                )

        if not hay_datos:
            print("No hay puntuaciones registradas todavía.")

        print(" ")
        print("¿Qué quieres hacer ahora?")
        print("1 - Realizar un cuestionario\n2 - Volver al menú de inicio")
        op = self.utilidades.eleccion_doble()
        if op == "1":
            return "estudiar"
        else:
            return "inicio"

    def menu_estudiar(self):
        print(" ")
        self.utilidades.esperar()
        print("¿Qué tipo de cuestionario quieres realizar?")
        print("1 - Cuestionario de alternativas\n2 - Cuestionario abierto")
        op = self.utilidades.eleccion_doble()
        self.utilidades.esperar()
        if op == "1":
            return "alternativas"
        else:
            return "abierto"

    def preparacion(self):
        print(" ")
        print("*" * 100)
        print("                    Cuestionario de Estudio - Metodología Ágil")
        print("*" * 100)
        self.nombre = input("\nNombre: ").strip()
        print("Elija el tipo de cuestionario:")
        print("1 - Corto : 13 Preguntas\n2 - Largo : 26 Preguntas")
        self.tipo_cuestionario = self.utilidades.eleccion_doble()

        return self.tipo_cuestionario

    def pregunta(self, cuestionario):
        cues = cuestionario
        pts = 0
        print(f"Comencemos {self.nombre}, ¡Éxito!")
        self.utilidades.esperar()
        self.utilidades.esperar()
        self.utilidades.esperar()
        self.utilidades.esperar()
        for i in range(len(cues)):
            print(" ")
            print("=" * 100)
            print(f"Pregunta número : {i + 1} ")
            print("=" * 100)
            print(cues[i]["p"])
            print(cues[i]["a"])
            print("-" * 100)
            res = input(">>>>> Respuesta: ").strip()
            print("-" * 100)
            self.utilidades.esperar()
            if res == cues[i]["r"]:
                print("\n::::::::::::::::::::     ¡MUY BIEN!     ::::::::::::::::::::")
                bien = True
            else:
                print("\n::::::::::::::::::::     ERROR :(     ::::::::::::::::::::")
                bien = False
            self.utilidades.esperar()
            print(f"\nAlternativa Correcta: {cues[i]['r']}")
            print(f"{cues[i]['m']}")
            self.utilidades.esperar()
            self.utilidades.esperar()
            if bien:
                print("\nPuntaje: +1")
                pts = pts + 1
            else:
                print("\nPuntaje: 0")
            print(f"Total:{pts}")
            print(" ")
            print("_" * 100)
            print(" ")
            self.utilidades.avanzar()
            print(" ")
            self.utilidades.esperar()

        nota = self.utilidades.calcular_notas(pts, len(cues))
        return [self.nombre, len(cues), pts, nota]

    def puntaje_total(self, pts: int, nota: float):
        self.utilidades.esperar()
        self.utilidades.esperar()
        print(f"\n¡Gracias por Jugar {self.nombre}!")
        self.utilidades.esperar()
        print("\nInforme de tu Desempeño:\n")
        print(f"{'NOMBRE':<20} | {'PUNTOS':<10} | {'NOTA':>4}")
        print("-" * 50)
        print(f"{self.nombre:<20} | {pts:<10} | {nota:>4}")
        print(" ")
        print("¿Qué quieres hacer ahora?")
        print("1 - Volver al menú de inicio\n2 - Terminar el programa")
        op = self.utilidades.eleccion_doble()
        if op == "1":
            return "inicio"
        else:
            return "salir"
