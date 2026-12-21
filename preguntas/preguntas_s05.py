def preguntas_sumativa_05() -> list[dict]:
    p09 = {
        "41": pregunta_41,
        "42": pregunta_42,
        "43": pregunta_43,
        "44": pregunta_44,
    }
    p10 = {
        "46": pregunta_46,
        "47": pregunta_47,
        "48": pregunta_48,
        "49": pregunta_49,
    }
    return [p09, p10]


pregunta_41 = {
    "p": "En la etapa de entregables iniciales de un proyecto de software. ¿Cuál de las siguientes opciones"
    "\ndescribe correctamente la actividad relacionada con la definición de objetivos y alcance?.",
    "a": (
        "\n1 - Identificar y comprender claramente los objetivos del proyecto."
        "\n2 - Establecer los límites del proyecto, definir las funciones y características clave del software."
        "\n3 - Dividir el proyecto en tareas más pequeñas y manejables."
        "\n4 - Estimar la cantidad de tiempo necesario para completar cada tarea."
    ),
    "r": "2",
    "m": "Establecer los límites del proyecto, definir las funciones y características clave del software. En"
    "\nesta fase, es crucial delinear claramente qué se espera lograr con el proyecto y cuáles son"
    "\nsus límites y características fundamentales.",
}

pregunta_42 = {
    "p": "En la etapa de entregables iniciales de un proyecto de software. ¿Cuál de los siguientes enunciados"
    "\nes esencial respecto a la estimación de tiempos y recursos?",
    "a": (
        "\n1 - Dividir el proyecto en tareas más pequeñas y manejables."
        "\n2 - Estimar la cantidad de tiempo necesario para completar cada tarea."
        "\n3 - Determinar la secuencia lógica en la que deben llevarse a cabo las actividades."
        "\n4 - Utilizar herramientas de gestión de proyectos para elaborar un cronograma visual."
    ),
    "r": "2",
    "m": "Estimar la cantidad de tiempo necesario para completar cada tarea. En esta fase, es esencial"
    "\ncalcular el tiempo requerido para cada tarea y asignar recursos adecuados.",
}

pregunta_43 = {
    "p": "En proyectos de TI. ¿Cuál de los siguientes enunciados es uno de los beneficios de la estructura"
    "\nde desglose de trabajo (EDT)?",
    "a": (
        "\n1 - Claridad y comprensión de las tareas y sus interrelaciones."
        "\n2 - Establece los límites del proyecto."
        "\n3 - Define las funciones y características clave del software."
        "\n4 - Desglosa el proyecto en partes gestionables."
    ),
    "r": "4",
    "m": "La EDT descompone el proyecto en partes gestionables, lo que facilita la gestión y el monitoreo"
    "\nefectivo. Proporciona una visión estructurada y detallada de las actividades necesarias"
    "\npara lograr el éxito del proyecto, lo que contribuye a la claridad y comprensión de las"
    "\ntareas y sus interrelaciones.",
}

pregunta_44 = {
    "p": "¿Cuál de los siguientes enunciados es uno de los principios clave de la estructura de desglose"
    "\nde trabajo (EDT)?",
    "a": (
        "\n1 - Superposición de responsabilidades y alcances entre ramas de la EDT."
        "\n2 - Identificación de tareas críticas y de control."
        "\n3 - Jerarquía, cada nivel se descompone en subniveles más detallados."
        "\n4 - Establecimiento de límites del proyecto."
    ),
    "r": "3",
    "m": "Uno de los principios clave de la EDT es la jerarquía, donde cada nivel se descompone en"
    "\nsubniveles más detallados. Este principio ayuda a organizar las tareas de manera"
    "\nestructurada y facilita la gestión del proyecto.",
}


pregunta_46 = {
    "p": "En la metodología Scrum. ¿Cuál de los siguientes enunciados se relaciona con el objetivo principal"
    "\nde la Revisión de Sprint?",
    "a": (
        "\n1 - Establecer los objetivos para el próximo Sprint y planificar las tareas necesarias."
        "\n2 - Compartir actualizaciones sobre el progreso diario y abordar cualquier impedimento."
        "\n3 - Revisar y demostrar el trabajo completado durante el Sprint."
        "\n4 - Reflexionar sobre el Sprint pasado, identificar mejoras y planificar ajustes para el próximo Sprint."
    ),
    "r": "3",
    "m": "La Revisión de Sprint se centra en mostrar y evaluar el trabajo realizado durante el Sprint.",
}

pregunta_47 = {
    "p": "El equipo Scrum se encuentra reunido por 1 hora 45 minutos para revisar y adaptar el proceso de trabajo"
    "\ndel equipo en búsqueda de la eficiencia y colaboración, que los ha desafiado en el Proyecto de"
    "\ndesarrollo de una aplicación de inventario para una PYME. Determina - ¿En qué tipo de Reunión de"
    "\ntrabajo están los participantes?",
    "a": (
        "\n1 - Reunión planificación de sprint."
        "\n2 - Reunión diaria."
        "\n3 - Retrospectiva de sprint."
        "\n4 - Revisión de sprint."
    ),
    "r": "3",
    "m": "La Retrospectiva de sprint, se centra en la mejora continua del proceso.",
}

pregunta_48 = {
    "p": "Iniciando el proyecto de desarrollo de una aplicación móvil para una empresa de locomoción colectiva, el"
    "\nequipo Scrum se reúne a planear los lineamientos para organizar sus Reuniones diarias. ¿Cuál de las"
    "\nsiguientes recomendaciones sería una buena práctica a incorporar en este contexto?",
    "a": (
        "\n1 - Reunirse al menos 1 hora diaria, abordando las situaciones de dificultad diaria."
        "\n2 - Reunirse 15 minutos diarios, abordando lo actual y situaciones de dificultad."
        "\n3 - Reunirse 2 horas cada 15 días, abordando el trabajo completado durante el sprint."
        "\n4 - Las reuniones diarias mejor evitarlas porque limita el tiempo de trabajo de cada miembro del equipo Scrum."
    ),
    "r": "2",
    "m": "La Reunión diaria se limita a 15 minutos para mantenerla breve y enfocada, se centra en mantener"
    "\nal equipo informado sobre el progreso y superar obstáculos diarios.",
}

pregunta_49 = {
    "p": "En una empresa de TI, requieren actualizar el Protocolo de buenas prácticas que permita guiar la"
    "\nimplementación de Reuniones de marco Scrum. ¿Cuál de los siguientes consejos consideras"
    "\ndebiera estar excluido de este Protocolo?",
    "a": (
        "\n1 - El equipo se reunirá los miércoles de cada quincena y abordará sólo temas urgentes o muy relevantes."
        "\n2 - En las reuniones sólo los miembros con rol principal podrán brindar soluciones a los problemas planteados."
        "\n3 - En cada reunión, todos los miembros tendrán la oportunidad de compartir sus progresos y sus dificultades."
        "\n4 - En reunión de revisión del Sprint, se destacarán los logros alcanzados por el equipo."
    ),
    "r": "2",
    "m": "Se considera una mala práctica - En las reuniones sólo los miembros con rol principal podrán brindar"
    "\nsoluciones a los problemas planteados, - dado que un buen consejo es fomentar la participación"
    "\nactiva, asegurando que todos los miembros del equipo tengan la oportunidad de compartir sus"
    "\nactualizaciones y expresar sus preocupaciones.",
}
