def preguntas_sumativa_02() -> list[dict]:
    p03 = {
        "11": pregunta_11,
        "12": pregunta_12,
        "13": pregunta_13,
        "14": pregunta_14,
        "15": pregunta_15,
    }
    p04 = {
        "16": pregunta_16,
        "17": pregunta_17,
        "18": pregunta_18,
        "19": pregunta_19,
        "20": pregunta_20,
    }
    return [p03, p04]


pregunta_11 = {
    "p": "¿Cuál de las siguientes opciones NO es un recurso clave que debe considerarse en la gestión de un"
    "\nproyecto de Tecnologías de la Información (TI) al seleccionar una metodología ágil?",
    "a": (
        "\n1 - Roles y responsabilidades claramente definidos."
        "\n2 - Acceso a entornos de prueba y producción."
        "\n3 - Tamaño de pantalla y resolución."
        "\n4 - Flexibilidad en el cronograma."
    ),
    "r": "3",
    "m": "La resolución de la pantalla no es un recurso clave en la gestión de proyectos de TI."
    "\nLa flexibilidad en el cronograma y los roles bien definidos son aspectos importantes a considerar.",
}

pregunta_12 = {
    "p": "¿Qué implica la 'Secuencia de Tareas' al organizar un proyecto de TI con una carta Gantt?",
    "a": (
        "\n1 - Estimar el tiempo necesario para completar cada tarea."
        "\n2 - Identificar los recursos necesarios para cada tarea."
        "\n3 - Establecer la secuencia lógica de las tareas."
        "\n4 - Desglosar el trabajo en actividades específicas."
    ),
    "r": "3",
    "m": "La secuencia de tareas de una carta Gantt siempre debe estar ordenada de forma lógica"
    "\nsegún las tareas del desarrollo.",
}

pregunta_13 = {
    "p": "¿Cuál de las siguientes opciones NO es un aspecto relacionado con la gestión de recursos financieros"
    "\nen un proyecto de TI?",
    "a": (
        "\n1 - Presupuesto asignado para el proyecto."
        "\n2 - Costos asociados con herramientas y licencias."
        "\n3 - Tarifas de consultoría de marketing."
        "\n4 - Flexibilidad en el cronograma."
    ),
    "r": "3",
    "m": "Las tarifas de consultoría de marketing no están directamente relacionadas con los recursos"
    "\nfinancieros específicos para un proyecto de TI.",
}

pregunta_14 = {
    "p": "¿Por qué es importante la transparencia en la comunicación entre el equipo y las partes interesadas"
    "\nen un proyecto de TI?",
    "a": (
        "\n1 - Para aumentar la complejidad del proyecto."
        "\n2 - Para ocultar información crítica."
        "\n3 - Para garantizar la confusión."
        "\n4 - Para facilitar la comprensión y la colaboración."
    ),
    "r": "4",
    "m": "La transparencia en la comunicación es clave para facilitar la comprensión y la colaboración"
    "\nentre el equipo y las partes interesadas.",
}

pregunta_15 = {
    "p": "¿Cuál es uno de los pasos generales para organizar un proyecto de TI mediante una carta Gantt?",
    "a": (
        "\n1 - Identificar recursos humanos."
        "\n2 - Establecer la secuencia de tareas."
        "\n3 - Gestionar cambios en los requisitos."
        "\n4 - Evaluar la complejidad del proyecto."
    ),
    "r": "2",
    "m": "Establecer la secuencia de tareas es un paso clave al organizar un proyecto de TI con una carta Gantt."
    "\nEsto implica definir el orden lógico en el que deben realizarse las tareas.",
}

pregunta_16 = {
    "p": "¿Cuál es uno de los roles clave del jefe de proyecto en la optimización de recursos?",
    "a": (
        "\n1 - Desarrollar software."
        "\n2 - Gestionar el presupuesto."
        "\n3 - Mantener la infraestructura tecnológica."
        "\n4 - Planificar estratégicamente."
    ),
    "r": "4",
    "m": "El jefe de proyecto desempeña un papel crucial en la planificación estratégica para alinear"
    "\neficazmente los recursos con los objetivos del proyecto.",
}

pregunta_17 = {
    "p": "¿En qué consiste una organización centralizada de TI?",
    "a": (
        "\n1 - Cada unidad tiene su propio equipo de TI."
        "\n2 - La gestión de TI se concentra en una única unidad central."
        "\n3 - Se asignan profesionales de TI a proyectos específicos."
        "\n4 - Los servicios de TI se consideran funciones compartidas."
    ),
    "r": "2",
    "m": "En una organización centralizada de TI, la gestión y toma de decisiones relacionadas con TI se"
    "\nconcentran en una única unidad central.",
}

pregunta_18 = {
    "p": "¿Qué tipo de organización de TI permite una mayor flexibilidad y colaboración entre diferentes áreas?",
    "a": (
        "\n1 - Centralizada.\n2 - Descentralizada.\n3 - Matricial.\n4 - Basada en proyectos."
    ),
    "r": "3",
    "m": "La estructura matricial permite una mayor flexibilidad y colaboración entre diferentes áreas al"
    "\nasignar profesionales de TI tanto a equipos funcionales como a proyectos específicos.",
}

pregunta_19 = {
    "p": "¿En qué se centra una organización basada en servicios de TI?",
    "a": (
        "\n1 - Desarrollo de software."
        "\n2 - Ofrecer servicios específicos de TI."
        "\n3 - Mantenimiento de la infraestructura tecnológica."
        "\n4 - Proyectos específicos de corta duración."
    ),
    "r": "2",
    "m": "Una organización basada en servicios se centra en ofrecer servicios específicos de TI, cada uno"
    "\ncon su propio equipo responsable de desarrollo, mantenimiento y mejora continua.",
}

pregunta_20 = {
    "p": "¿Qué tipo de sistema de información proporciona acceso rápido a información interna y externa"
    "\nen formato gráfico?",
    "a": (
        "\n1 - Sistema de apoyo a la toma de decisiones."
        "\n2 - Sistema de información de gestión."
        "\n3 - Sistema de procesamiento de transacciones."
        "\n4 - Sistema de información ejecutiva."
    ),
    "r": "4",
    "m": "Los sistemas de información ejecutiva proporcionan un acceso rápido a información interna y"
    "\nexterna, presentada a menudo en formato gráfico.",
}
