def preguntas_sumativa_01() -> list[dict]:
    p01 = {
        "1": pregunta_01,
        "2": pregunta_02,
        "3": pregunta_03,
        "4": pregunta_04,
        "5": pregunta_05,
    }
    p02 = {
        "6": pregunta_06,
        "7": pregunta_07,
        "8": pregunta_08,
        "9": pregunta_09,
        "10": pregunta_10,
    }
    return [p01, p02]


pregunta_01 = {
    "p": "¿Cuál es una característica fundamental de las Metodologías Ágiles según la información?",
    "a": (
        "\n1 - Planificación rigurosa y bien definida."
        "\n2 - Adaptabilidad y capacidad de respuesta a los cambios."
        "\n3 - Entregas finales extensivas."
        "\n4 - Comunicación formal limitada."
    ),
    "r": "2",
    "m": "Las Metodologías Ágiles destacan por su enfoque en la adaptabilidad, permitiendo a los equipos"
    "\nresponder de manera ágil a cambios en los requisitos del proyecto.",
}

pregunta_02 = {
    "p": "¿Qué se promueve activamente en las Metodologías Ágiles para facilitar la retroalimentación temprana?",
    "a": (
        "\n1 - Planificación detallada."
        "\n2 - Documentación extensiva."
        "\n3 - Entrega incremental de funcionalidades."
        "\n4 - Iteraciones al fin del ciclo."
    ),
    "r": "3",
    "m": "Las Metodologías Ágiles fomentan la entrega incremental de funcionalidades, permitiendo la"
    "\nretroalimentación temprana y la detección rápida de problemas.",
}

pregunta_03 = {
    "p": "Según el 'Manifiesto Ágil', ¿cuál de los siguientes principios destaca la importancia de"
    "\nla comunicación cara a cara?",
    "a": (
        "\n1 - Individuos e interacciones sobre procesos y herramientas."
        "\n2 - Software funcionando sobre documentación extensiva."
        "\n3 - Colaboración con el cliente sobre negociación contractual."
        "\n4 - Respuesta ante el cambio sobre seguir un plan."
    ),
    "r": "1",
    "m": "El 'Manifiesto Ágil' destaca la importancia de la comunicación directa entre individuos, priorizándola"
    "\nsobre procesos y herramientas.",
}

pregunta_04 = {
    "p": "En comparación con las metodologías tradicionales, ¿cómo abordan las metodologías ágiles"
    "\nla flexibilidad y la adaptabilidad?",
    "a": (
        "\n1 - Suelen adoptar un enfoque de entrega al final del ciclo de desarrollo."
        "\n2 - Priorizan la adaptabilidad y la capacidad de respuesta a los cambios."
        "\n3 - Fomentan una comunicación formal y limitada."
        "\n4 - No promueven la colaboración activa."
    ),
    "r": "2",
    "m": "Las Metodologías Ágiles se destacan al priorizar la adaptabilidad y la capacidad de"
    "\nrespuesta a cambios, en contraste con los planes predefinidos y secuenciales de las metodologías tradicionales.",
}

pregunta_05 = {
    "p": "¿Cuál es uno de los problemas asociados a las metodologías tradicionales que las"
    "\nmetodologías ágiles buscan superar?",
    "a": (
        "\n1 - Comunicación cara a cara."
        "\n2 - Satisfacción del cliente mediante entregas frecuentes."
        "\n3 - Colaboración con el cliente."
        "\n4 - Entrega incremental de funcionalidades."
    ),
    "r": "4",
    "m": "Las metodologías ágiles buscan superar la limitación de las metodologías tradicionales"
    "\nal promover la entrega incremental de funcionalidades para una mejor adaptación a las necesidades cambiantes del cliente.",
}

pregunta_06 = {
    "p": "¿Qué metodología ágil se caracteriza por organizar el desarrollo en iteraciones llamadas"
    "\nsprints, fomentando la colaboración y adaptación continua mediante roles y reuniones estructuradas?",
    "a": ("\n1 - Kanban.\n2 - Lean.\n3 - Scrum.\n4 - Crystal."),
    "r": "3",
    "m": "La metodología que organiza el desarrollo en iteraciones llamadas sprints, fomenta la"
    "\ncolaboración y adaptación continua mediante roles y reuniones estructuradas es Scrum.",
}

pregunta_07 = {
    "p": "¿Cuál de las siguientes metodologías ágiles se inspira en el sistema de producción"
    "\nde Toyota, buscando eliminar el desperdicio, optimizar el flujo de trabajo y mejorar"
    "\nla entrega de valor de manera continua?",
    "a": ("\n1 - XP (Programación Extrema).\n2 - Lean.\n3 - Kanban.\n4 - Crystal."),
    "r": "2",
    "m": "La metodología que se inspira en el sistema de producción de Toyota, buscando"
    "\neliminar el desperdicio y mejorar la entrega de valor de manera continua, es Lean.",
}

pregunta_08 = {
    "p": "En el desarrollo de un sistema de control de versiones, ¿qué enfoque ágil sería más"
    "\napropiado debido a sus prácticas de desarrollo centradas en la calidad y la retroalimentación constante?",
    "a": ("\n1 - Crystal.\n2 - Kanban.\n3 - XP.\n4 - Scrum."),
    "r": "3",
    "m": "En el desarrollo de un sistema de control de versiones, el enfoque ágil más"
    "\napropiado sería XP (Programación Extrema), debido a sus prácticas centradas en la"
    "\ncalidad y la retroalimentación constante.",
}

pregunta_09 = {
    "p": "Para la construcción de un software de gestión de inventario, ¿qué metodología"
    "\nágil sería beneficiosa para optimizar procesos, eliminar desperdicios y mejorar"
    "\nla eficiencia en la entrega de funcionalidades?",
    "a": (
        "\n1 - Scrum.\n2 - Crystal.\n3 - Lean.\n4 - No promueven la colaboración activa."
    ),
    "r": "3",
    "m": "Para la construcción de un software de gestión de inventario, la metodología ágil"
    "\nbeneficiosa sería Lean, ya que busca optimizar procesos, eliminar desperdicios y"
    "\nmejorar la eficiencia en la entrega de funcionalidades.",
}

pregunta_10 = {
    "p": "¿En qué contexto una metodología ágil como Feature-Driven Development (FDD)"
    "\npodría ser aplicada de manera adecuada?",
    "a": (
        "\n1 - Desarrollo de una aplicación móvil."
        "\n2 - Mantenimiento y mejoras continuas en un sistema de comercio electrónico."
        "\n3 - Construcción de un sistema de gestión de contenido."
        "\n4 - Creación de un sistema de reservas para una pequeña empresa."
    ),
    "r": "3",
    "m": "La metodología Feature-Driven Development (FDD) se aplicaría adecuadamente en la"
    "\nconstrucción de un sistema de gestión de contenido, ya que se centra en el desarrollo"
    "\nde características específicas de manera incremental y guiada por funcionalidades.",
}
