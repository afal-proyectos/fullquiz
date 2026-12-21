from app.ia_evaluador import clave_configurada, evaluar_respuesta
from app.vista_utils import Utilidades


class VistaAbierta:
    def __init__(
        self,
    ):
        self.utilidades = Utilidades()
        self.nombre: str | None = None
        self.tipo_cuestionario: str | None = None

    def preparacion(self):
        if not clave_configurada():
            print()
            print("No se encontró la clave GEMINI_API_KEY en el archivo .env.")
            print("Crea un archivo .env en la raíz del proyecto con la línea:")
            print("GEMINI_API_KEY=tu_clave_aqui")
            self.utilidades.avanzar()
            return None

        print()
        print("*" * 100)
        print("                    Cuestionario Abierto - Metodología Ágil")
        print("*" * 100)
        self.nombre = input("\nNombre: ").strip()
        print("Elige el tipo de cuestionario abierto:")
        print(
            "1 - Corto: 6 preguntas (1 por paquete)\n2 - Largo: 12 preguntas (2 por paquete)"
        )
        self.tipo_cuestionario = self.utilidades.eleccion_doble()

        if self.tipo_cuestionario == "1":
            return 6
        else:
            return 12

    def pregunta(self, cuestionario):
        cues = cuestionario
        pts = 0
        print(f"Comencemos {self.nombre}, ¡Éxito!")
        self.utilidades.esperar()
        self.utilidades.esperar()
        self.utilidades.esperar()
        self.utilidades.esperar()

        for i in range(len(cues)):
            print()
            print("=" * 100)
            print(f"Pregunta número: {i + 1}")
            print("=" * 100)
            print(cues[i]["p"])
            print("-" * 100)
            res = input(">>>>> Tu respuesta: ").strip()
            print("-" * 100)
            self.utilidades.esperar()

            if res == "":
                puntaje = 0
                comentario = "No respondiste la pregunta. Se asigna puntaje 0."
            else:
                print("\nEvaluando tu respuesta con IA...")
                puntaje, comentario = evaluar_respuesta(
                    cues[i]["p"], cues[i]["respuesta_esperada"], res
                )

            if puntaje == 3:
                print("\n::::::::::::::::::::     ¡EXCELENTE!     ::::::::::::::::::::")
            elif puntaje == 2:
                print("\n::::::::::::::::::::     ¡BIEN!     ::::::::::::::::::::")
            elif puntaje == 1:
                print("\n::::::::::::::::::::     CERCA     ::::::::::::::::::::")
            else:
                print("\n::::::::::::::::::::     ERROR :(     ::::::::::::::::::::")

            self.utilidades.esperar()
            print(f"\nPuntaje: {puntaje}/3")
            print(f"Retroalimentación: {comentario}")
            print("\nRespuesta esperada:")
            print(cues[i]["respuesta_esperada"])
            self.utilidades.esperar()
            self.utilidades.esperar()

            pts = pts + puntaje
            print(f"\nTotal: {pts}/{len(cues) * 3}")
            print()
            print("_" * 100)
            print()
            self.utilidades.avanzar()
            print()
            self.utilidades.esperar()

        nota = self.utilidades.calcular_notas(pts, len(cues) * 3)
        return [self.nombre, len(cues), pts, nota]

    def puntaje_total(self, pts: int, nota: float):
        self.utilidades.esperar()
        self.utilidades.esperar()
        print(f"\n¡Gracias por jugar, {self.nombre}!")
        self.utilidades.esperar()
        print("\nInforme de tu desempeño:\n")
        print(f"{'NOMBRE':<20} | {'PUNTOS':<10} | {'NOTA':>4}")
        print("-" * 50)
        print(f"{self.nombre:<20} | {pts:<10} | {nota:>4}")
        print()
        print("¿Qué quieres hacer ahora?")
        print("1 - Volver al menú de inicio\n2 - Terminar el programa")
        op = self.utilidades.eleccion_doble()
        if op == "1":
            return "inicio"
        else:
            return "salir"
