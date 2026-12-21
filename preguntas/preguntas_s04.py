def preguntas_sumativa_04() -> list[dict]:
    p07 = {
        "31": pregunta_31,
        "32": pregunta_32,
        "33": pregunta_33,
        "34": pregunta_34,
        "35": pregunta_35,
    }
    p08 = {
        "36": pregunta_36,
        "37": pregunta_37,
        "38": pregunta_38,
        "39": pregunta_39,
        "40": pregunta_40,
    }
    return [p07, p08]


pregunta_31 = {
    "p": "En un proyecto de desarrollo de una aplicación con nuevas funcionalidades para un sitio de comercio"
    "\nelectrónico, el equipo Scrum planea en su reunión de Planificación de Sprint cómo se va a hacer el"
    "\ntrabajo. ¿Cuál de las siguientes opciones debería ser el foco principal a considerar en esta parte del evento?",
    "a": (
        "\n1 - Definir el trabajo prioritario del backlog."
        "\n2 - Comprender la magnitud del trabajo."
        "\n3 - Presentar los elementos prioritarios del backlog."
        "\n4 - Estimar el esfuerzo necesario para completar las tareas."
    ),
    "r": "4",
    "m": "La parte 2 de la reunión de planificación de sprint se centra en cómo se va a realizar el trabajo. El equipo"
    "\nde desarrollo trabaja para descomponer los elementos del backlog en tareas más pequeñas, estimar el"
    "\nesfuerzo necesario y comprometerse con un conjunto de trabajo para el sprint.",
}

pregunta_32 = {
    "p": "El equipo Scrum que desarrolla una aplicación móvil de reservas de hotel ha finalizado su reunión de"
    "\nplanificación de sprint, ¿cuál es el siguiente paso para visualizar el progreso del trabajo?",
    "a": (
        "\n1 - Reunión de revisión de sprint."
        "\n2 - Tablero de tareas (Task Board)."
        "\n3 - Compromiso del equipo."
        "\n4 - Preparación del Backlog del Producto."
    ),
    "r": "2",
    "m": "Después de la reunión de planificación de sprint, el equipo utiliza un tablero de tareas (como un"
    "\ntablero Scrum o un tablero Kanban) para visualizar el progreso del trabajo durante el sprint.",
}

pregunta_33 = {
    "p": "¿Qué se espera que haga el equipo de desarrollo al final de la reunión de planificación"
    "\nde sprint en Scrum?",
    "a": (
        "\n1 - Definir objetivos del sprint."
        "\n2 - Descomponer elementos del backlog en tareas."
        "\n3 - Hacer un compromiso formal de completar las tareas seleccionadas durante el sprint."
        "\n4 - Presentar los elementos prioritarios del backlog."
    ),
    "r": "3",
    "m": "Al final de la reunión, el equipo de desarrollo hace un compromiso formal de completar las tareas"
    "\nseleccionadas durante el sprint. Este compromiso es esencial para mantener la transparencia"
    "\ny la responsabilidad en el equipo.",
}

pregunta_34 = {
    "p": "¿En qué tipo de proyectos resulta beneficioso gestionar con un enfoque ágil Scrum?",
    "a": (
        "\n1 - Proyectos pequeños."
        "\n2 - Proyectos medianos."
        "\n3 - Proyectos grandes."
        "\n4 - Proyectos de larga duración."
    ),
    "r": "1",
    "m": "En proyectos pequeños, Scrum resulta beneficioso porque su enfoque incremental y colaborativo"
    "\nfacilita la adaptación a los cambios y la entrega de valor en ciclos cortos.",
}

pregunta_35 = {
    "p": "¿Cuál de los siguientes aspectos es esencial considerar en la gestión de proyectos grandes"
    "\no de larga duración?",
    "a": (
        "\n1 - Equipos pequeños y multifuncionales."
        "\n2 - Planificación detallada del proyecto."
        "\n3 - Estructuras de desglose de trabajo (EDT)."
        "\n4 - Metodologías mixtas."
    ),
    "r": "3",
    "m": "En proyectos grandes o de larga duración, se utilizan Estructuras de Desglose de Trabajo (EDT)"
    "\npara dividir el proyecto en etapas y tareas más manejables. Cada etapa puede tener su propio"
    "\nequipo y planificación específica.",
}

pregunta_36 = {
    "p": "¿Cuál de las siguientes opciones corresponde al significado de 'Kanban' en japonés?",
    "a": (
        "\n1 - Tarjeta visual."
        "\n2 - Tablero didáctico."
        "\n3 - Flujo de trabajo."
        "\n4 - Proceso de producción."
    ),
    "r": "1",
    "m": "Kanban se traduce como 'tarjeta visual' o 'tablero visual' en japonés.",
}

pregunta_37 = {
    "p": "¿Cuál de las siguientes opciones representa el principio fundamental de Kanban para mejorar la eficiencia?",
    "a": (
        "\n1 - Aumentar el trabajo en curso."
        "\n2 - Limitar el trabajo en curso (WIP)."
        "\n3 - Eliminar el tablero visual."
        "\n4 - Ignorar el flujo de trabajo."
    ),
    "r": "2",
    "m": "El principio fundamental de Kanban es limitar el trabajo en curso para evitar la congestión y"
    "\nmejorar la velocidad de entrega.",
}

pregunta_38 = {
    "p": "¿Cuál de las siguientes opciones representa el significado de las tarjetas en un tablero"
    "\nvisual Kanban?",
    "a": (
        "\n1 - Etapas del proceso.\n2 - Nombres de los equipos.\n3 - Código de colores.\n4 - Números de identificación."
    ),
    "r": "1",
    "m": "Las tarjetas representan tareas y se mueven entre columnas que representan diferentes"
    "\netapas del proceso.",
}

pregunta_39 = {
    "p": "¿Cuál de las siguientes opciones es el objetivo de 'Stop Starting, Start Finishing' en Kanban?",
    "a": (
        "\n1 - Priorizar nuevas tareas."
        "\n2 - Limitar el trabajo en curso."
        "\n3 - Iniciar múltiples tareas a la vez."
        "\n4 - Ignorar el flujo de trabajo."
    ),
    "r": "2",
    "m": "Este principio destaca la importancia de finalizar tareas antes de comenzar nuevas.",
}

pregunta_40 = {
    "p": "¿Cuál de las siguientes herramientas populares para implementar Kanban ofrece funciones avanzadas"
    "\ncomo análisis de flujo, informes y seguimiento del tiempo?",
    "a": ("\n1 - Trello.\n2 - Asana.\n3 - Kanbanize.\n4 - Monday.com."),
    "r": "3",
    "m": "Kanbanize es conocido por ofrecer funciones avanzadas en la gestión Kanban, como análisis"
    "\nde flujo y seguimiento del tiempo.",
}
