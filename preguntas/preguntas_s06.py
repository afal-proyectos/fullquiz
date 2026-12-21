def preguntas_sumativa_06() -> list[dict]:
    p11 = {
        "51": pregunta_51,
        "52": pregunta_52,
        "53": pregunta_53,
    }
    p12 = {
        "54": pregunta_54,
        "55": pregunta_55,
        "56": pregunta_56,
    }
    p13 = {"57": pregunta_57, "58": pregunta_58, "59": pregunta_59}

    return [p11, p12, p13]


pregunta_51 = {
    "p": "En el contexto de análisis y diseño de sistemas, ¿cuál es el propósito fundamental de los diagramas"
    "\nde casos de uso?",
    "a": (
        "\n1 - Representar la estructura interna del sistema."
        "\n2 - Capturar, comunicar y validar los requisitos funcionales del sistema desde la perspectiva del usuario."
        "\n3 - Definir la implementación técnica del software."
        "\n4 - Mostrar la secuencia exacta de procesos y acciones."
    ),
    "r": "2",
    "m": "Los diagramas de casos de uso son esenciales para capturar, comunicar y validar los requisitos funcionales"
    "\nde un sistema desde la perspectiva del usuario. Se centran en cómo los usuarios interactúan con el"
    "\nsistema para lograr objetivos específicos.",
}

pregunta_52 = {
    "p": "En los diagramas de casos de uso, ¿cuál es la función principal de la inclusión?",
    "a": (
        "\n1 - Representar comportamientos excluyentes entre diferentes casos de uso."
        "\n2 - Mostrar cómo los usuarios interactúan con el sistema."
        "\n3 - Evitar la repetición de comportamientos comunes compartidos por varios casos de uso."
        "\n4 - Indicar situaciones excepcionales durante la ejecución del caso de uso."
    ),
    "r": "3",
    "m": "La inclusión se utiliza para evitar la repetición de comportamientos comunes compartidos por"
    "\nvarios casos de uso. Permite colocar esos comportamientos en un caso de uso separado, que"
    "\nluego es incluido por casos de uso específicos.",
}

pregunta_53 = {
    "p": "En el contexto de facilitar la comunicación con stakeholders no técnicos, ¿cuál es uno de los beneficios"
    "\nclave de los diagramas de casos de uso?",
    "a": (
        "\n1 - Detallar la implementación técnica del sistema."
        "\n2 - Mostrar la secuencia exacta de acciones."
        "\n3 - Proporcionar una visión clara de cómo el sistema se utilizará en situaciones del mundo real."
        "\n4 - Centrarse en la perspectiva del desarrollador."
    ),
    "r": "3",
    "m": "Los diagramas de casos de uso son efectivos para comunicarse con los stakeholders no técnicos al proporcionar"
    "\nuna visión clara de cómo el sistema se utilizará en situaciones del mundo real. Facilitan la"
    "\ncomprensión de la funcionalidad desde la perspectiva del usuario.",
}

pregunta_54 = {
    "p": "En el contexto de TI, dentro del proceso de desarrollo de software, ¿cuál de los siguientes enunciados"
    "\nse relaciona mejor con la función que cumple la creación de mockups?",
    "a": (
        "\n1 - Codificación de líneas de código."
        "\n2 - Implementación de prototipos interactivos."
        "\n3 - Visualización precisa de interfaces de usuario y funcionalidades."
        "\n4 - Colaboración en la fase de programación."
    ),
    "r": "3",
    "m": "Los mockups proporcionan representaciones visuales estáticas que permiten esbozar y diseñar la apariencia"
    "\ne interacción de una aplicación antes de la programación, facilitando una visualización precisa de las"
    "\ninterfaces y funcionalidades.",
}


pregunta_55 = {
    "p": "Según la guía de aspectos clave para diseñar mockups en proyectos de TI, ¿cuál de las siguientes opciones"
    "\nes uno de los pasos esenciales a seguir?",
    "a": (
        "\n1 - Seleccionar herramientas de diseño."
        "\n2 - Definir la estructura y navegación."
        "\n3 - Mostrar cómo los usuarios interactúan con el sistema."
        "\n4 - Comprender los requisitos."
    ),
    "r": "1",
    "m": "Seleccionar las herramientas de diseño adecuadas es crucial al diseñar mockups, ya que influye en la"
    "\neficacia del proceso y la comunicación visual del diseño.",
}

pregunta_56 = {
    "p": "En la experiencia de usuario en proyectos de TI, ¿cuál de los siguientes aspectos es primordial considerar?",
    "a": (
        "\n1 - Diseño visual."
        "\n2 - Accesibilidad."
        "\n3 - Tipografía y color."
        "\n4 - Diseño responsivo."
    ),
    "r": "2",
    "m": "La accesibilidad es un aspecto clave de UX, asegurando que el producto sea accesible para usuarios con"
    "\ndiversas habilidades y discapacidades, lo cual contribuye a una experiencia positiva y satisfactoria"
    "\npara todos los usuarios.",
}

pregunta_57 = {
    "p": "En un proyecto de TI, ¿cuál de las siguientes afirmaciones describe adecuadamente la etapa de cierre?",
    "a": (
        "\n1 - Se centra exclusivamente en la entrega formal de productos o servicios."
        "\n2 - Implica la entrega formal de productos o servicios y la oportunidad de evaluar y documentar el proyecto."
        "\n3 - Se limita a consolidar logros, sin evaluar ni documentar el proyecto."
        "\n4 - Es solo un hito administrativo sin relevancia estratégica."
    ),
    "r": "2",
    "m": "La etapa de cierre no se limita solo a la entrega formal, sino que también incluye la evaluación"
    "\ny documentación del proyecto.",
}

pregunta_58 = {
    "p": "Para asegurar una conclusión efectiva y una transición exitosa en un proyecto de TI, ¿cuál de los"
    "\nsiguientes elementos es crucial en la etapa de cierre?",
    "a": (
        "\n1 - Evaluación de desempeño."
        "\n2 - Satisfacción del cliente."
        "\n3 - Cierre de contratos y acuerdos."
        "\n4 - Documentación y archivo, incluyendo manuales, informes de pruebas y otros documentos relevantes."
    ),
    "r": "4",
    "m": "La documentación y archivo son elementos esenciales para asegurar una conclusión efectiva y una"
    "\ntransición exitosa.",
}
pregunta_59 = {
    "p": "En un proyecto de TI, ¿cuál de los siguientes elementos es uno de los entregables finales comunes?",
    "a": (
        "\n1 - Reporte de progreso del proyecto."
        "\n2 - Lecciones aprendidas."
        "\n3 - Informes de pruebas y validación."
        "\n4 - Entrega de productos o servicios."
    ),
    "r": "3",
    "m": "Los informes de pruebas y validación son entregables finales comunes en la etapa final de un proyecto de TI.",
}
