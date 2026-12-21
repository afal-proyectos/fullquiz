def preguntas_sumativa_03() -> list[dict]:
    p03 = {
        "21": pregunta_21,
        "22": pregunta_22,
        "23": pregunta_23,
        "24": pregunta_24,
        "25": pregunta_25,
    }
    p04 = {
        "26": pregunta_26,
        "27": pregunta_27,
        "28": pregunta_28,
        "29": pregunta_29,
        "30": pregunta_30,
    }
    return [p03, p04]


pregunta_21 = {
    "p": "¿Cuál es el propósito de la reunión con el cliente en el contexto de Scrum?",
    "a": (
        "\n1 - Revisar el código fuente."
        "\n2 - Definir tareas específicas para el equipo."
        "\n3 - Obtener retroalimentación sobre incrementos anteriores."
        "\n4 - Establecer reglas de desarrollo."
    ),
    "r": "3",
    "m": "En Scrum, las reuniones con el cliente se centran en obtener retroalimentación"
    "\nsobre el trabajo previo y ajustar los requisitos según sea necesario.",
}

pregunta_22 = {
    "p": "¿Qué etapa en Scrum se enfoca en la revisión y priorización de elementos en el Product Backlog?",
    "a": (
        "\n1 - Planificación de Sprint."
        "\n2 - Reuniones de Refinement."
        "\n3 - Sprint Review."
        "\n4 - Planificación de la Revisión del Producto."
    ),
    "r": "4",
    "m": "Durante esta fase, el equipo Scrum revisa y prioriza elementos en el Product Backlog"
    "\nen colaboración con el Product Owner.",
}

pregunta_23 = {
    "p": "¿Qué se logra mediante el refinamiento continuo en Scrum?",
    "a": (
        "\n1 - Cambios radicales en el alcance del proyecto."
        "\n2 - Ajuste y clarificación de requisitos."
        "\n3 - Entrega final del producto."
        "\n4 - Priorización del Product Backlog."
    ),
    "r": "2",
    "m": "El refinamiento continuo permite ajustar y clarificar requisitos a medida que se"
    "\nobtiene mayor comprensión durante el desarrollo.",
}

pregunta_24 = {
    "p": "¿Cuál es el enfoque de Scrum en cuanto a la entrega de funcionalidades?",
    "a": (
        "\n1 - Entrega completa al final del proyecto."
        "\n2 - Entrega parcial en cada Sprint."
        "\n3 - Entrega solo al final del Sprint."
        "\n4 - Sin entregas hasta la aprobación final del cliente."
    ),
    "r": "2",
    "m": "Scrum sigue un enfoque incremental, entregando funcionalidades operativas al"
    "\nfinal de cada Sprint.",
}

pregunta_25 = {
    "p": "¿Por qué es esencial la colaboración constante con el Product Owner en Scrum?",
    "a": (
        "\n1 - Controlar las actividades del equipo."
        "\n2 - Evitar cambios en el Product Backlog."
        "\n3 - Garantizar la entrega de un producto alineado con las expectativas del cliente."
        "\n4 - Limitar la participación del cliente."
    ),
    "r": "3",
    "m": "La colaboración constante asegura que el equipo Scrum y el Product Owner estén"
    "\nalineados con las expectativas del cliente.",
}

pregunta_26 = {
    "p": "En una empresa de desarrollo de aplicaciones móviles, están aplicando Scrum para"
    "\ncrear una nueva aplicación de mensajería. El gerente de producto de la empresa representa"
    "\nlos intereses del cliente y del negocio, ¿cuál sería el rol específico en Scrum según"
    "\nel contexto planteado?",
    "a": (
        "\n1 - Scrum Master."
        "\n2 - Equipo de Desarrollo."
        "\n3 - Product Owner."
        "\n4 - Stakeholders."
    ),
    "r": "3",
    "m": "El Product Owner es el responsable de representar las necesidades y expectativas del cliente,"
    "\ndefinir funcionalidades y priorizar el backlog del producto.",
}

pregunta_27 = {
    "p": "En un proyecto de TI, en una reunión diaria de stand-up, el Scrum Master se entera de un problema"
    "\ntécnico importante que impide a su equipo avanzar en el trabajo. Reúne a su equipo para comprender"
    "\nmejor el problema y aplica soluciones, continuando así con el trabajo. ¿Qué función específica de"
    "\nScrum se relaciona con el contexto planteado?",
    "a": (
        "\n1 - Protección del equipo."
        "\n2 - Coaching."
        "\n3 - Facilitador del proceso."
        "\n4 - Eliminación de obstáculos."
    ),
    "r": "4",
    "m": "El Scrum Master tiene como función principal eliminar obstáculos que puedan afectar la productividad"
    "\ndel equipo.",
}

pregunta_28 = {
    "p": "El equipo de desarrollo está trabajando en una aplicación de gestión de proyectos."
    "\n¿Qué responsabilidad tiene el Product Owner en relación con el backlog del producto?",
    "a": (
        "\n1 - Protección del equipo."
        "\n2 - Colaboración."
        "\n3 - Desarrollo de historias de usuario."
        "\n4 - Definición de prioridades."
    ),
    "r": "4",
    "m": "El Product Owner es responsable de definir las prioridades del backlog del producto.",
}

pregunta_29 = {
    "p": "En un proyecto de desarrollo de una aplicación web, se adopta Scrum. ¿Cuál es uno"
    "\nde los principios clave de los Sprints que debería ser considerado por el equipo de"
    "\ndesarrollo en este contexto?",
    "a": (
        "\n1 - Duración variable."
        "\n2 - Duración fija."
        "\n3 - Duración sin límite."
        "\n4 - Duración determinada por el equipo."
    ),
    "r": "2",
    "m": "Los sprints tienen una duración fija y predefinida en Scrum.",
}

pregunta_30 = {
    "p": "En una empresa que trabaja en un proyecto de desarrollo de una aplicación de"
    "\ncomercio electrónico, aplicando Scrum, ¿qué se esperaría al final de cada Sprint?",
    "a": (
        "\n1 - Cambios en los objetivos."
        "\n2 - Reuniones informales."
        "\n3 - Incremento potencialmente entregable."
        "\n4 - Flexibilidad durante el Sprint."
    ),
    "r": "3",
    "m": "Al final de cada sprint, se espera un incremento potencialmente entregable"
    "\ndel producto en Scrum.",
}
