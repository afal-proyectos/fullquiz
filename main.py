from control_abierto import ControlAbierto
from control_preguntas import ControlPreguntas
from crud import Crud
from preguntas.listas import Lista
from vista_abierta import VistaAbierta
from vista_consola import VistaConsola


def main():
    crud = Crud()
    todas = Lista()
    control = ControlPreguntas(todas)
    control_abierto = ControlAbierto()
    vista = VistaConsola()
    vista_abierta = VistaAbierta()

    accion = "inicio"

    while True:
        if accion == "inicio":
            accion = vista.inicio()
        elif accion == "puntajes":
            dts = crud.mostrar_registros()
            accion = vista.ver_puntajes(dts)
        elif accion == "estudiar":
            accion = vista.menu_estudiar()
        elif accion == "alternativas":
            tipo_cuestionario = vista.preparacion()
            cuestionario = control.tipo_cuestionario(tipo_cuestionario)
            info = vista.pregunta(cuestionario)
            crud.guardar_puntaje_json(info)
            accion = vista.puntaje_total(info[2], info[3])
        elif accion == "abierto":
            tipo_cuestionario = vista_abierta.preparacion()
            if tipo_cuestionario is None:
                accion = "inicio"
            else:
                cuestionario = control_abierto.generar_cuestionario(
                    tipo_cuestionario
                )
                info = vista_abierta.pregunta(cuestionario)
                crud.guardar_puntaje_json(info)
                accion = vista_abierta.puntaje_total(info[2], info[3])
        elif accion == "salir":
            print("¡Hasta luego!")
            break


if __name__ == "__main__":
    main()
