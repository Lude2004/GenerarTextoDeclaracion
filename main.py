from proyecto import Proyecto
from herramientaia import HerramientaIA
from declaracion import Declaracion
from fase import Fase
from tarea import Tarea
from FaseSDLC import FaseSDLC

def simular_declaracion():
    # Definir fases y tareas usando instancias
    fases = []
    fases_tareas_dict = {
        FaseSDLC.ANALISIS: [
            "Generación de historias de usuario",
            "Identificación de requisitos funcionales y no funcionales",
            "Creación de casos de uso",
            "Elaboración de diagramas UML",
            "Análisis de stakeholders",
            "Definición de alcance del proyecto"
        ],
        FaseSDLC.DISENO: [
            "Diseño de arquitectura del sistema",
            "Creación de diagramas de clases",
            "Diseño de base de datos",
            "Diseño de interfaces de usuario",
            "Definición de patrones de diseño",
            "Especificación de APIs"
        ],
        FaseSDLC.IMPLEMENTACION: [
            "Generación de código base",
            "Debugging y corrección de errores",
            "Refactorización de código",
            "Documentación de código",
            "Implementación de algoritmos",
            "Generación de scripts de automatización"
        ],
        FaseSDLC.PRUEBAS: [
            "Generación de casos de prueba",
            "Creación de datos de prueba",
            "Escritura de pruebas unitarias",
            "Escritura de pruebas de integración",
            "Análisis de cobertura de código",
            "Generación de reportes de pruebas"
        ],
        FaseSDLC.DESPLIEGUE: [
            "Configuración de entornos",
            "Creación de scripts de despliegue",
            "Documentación de despliegue",
            "Configuración de CI/CD",
            "Generación de archivos de configuración"
        ],
        FaseSDLC.MANTENIMIENTO: [
            "Análisis de bugs reportados",
            "Generación de parches y actualizaciones",
            "Optimización de rendimiento",
            "Actualización de documentación",
            "Monitoreo y logging"
        ]
    }
    for nombre_fase, tareas_list in fases_tareas_dict.items():
        # Si nombre_fase es un Enum, usa .name o .value para obtener un string
        if hasattr(nombre_fase, 'name'):
            fase = Fase(nombre_fase.name)
        elif hasattr(nombre_fase, 'value'):
            fase = Fase(nombre_fase.value)
        else:
            fase = Fase(str(nombre_fase))
        for desc in tareas_list:
            tarea = Tarea(desc, fase)
            fase.tareas.append(tarea)
        fases.append(fase)
    
    # Crear instancia de proyecto
    proyecto = Proyecto()
    proyecto.titulo = input("\nIngrese el nombre del proyecto: ")
    proyecto.lider = input("\nIngrese el líder del proyecto: ")
    proyecto.metodologia = input("\nIngrese la metodología utilizada: ")
    
    # Miembros del equipo
    proyecto.miembros = []
    while True:
        nombre = input("\nIngrese el nombre del miembro (o 'fin' para terminar): ")
        if nombre.lower() == 'fin':
            break
        rol = input(f"\nIngrese el rol de {nombre}: ")
        proyecto.miembros.append({'nombre': nombre, 'rol': rol})
    
    # Herramientas IA
    herramientas = []
    while True:
        nombre = input("\nIngrese el nombre de la herramienta IA (o 'fin' para terminar): ")
        if nombre.lower() == 'fin':
            break
        version = input(f"\nIngrese la versión de {nombre}: ")
        herramienta = HerramientaIA()
        herramienta.nombre = nombre
        herramienta.version = version
        herramienta.fases_asistidas = {}
        for fase in fases:
            if input(f"\n¿{nombre} asistió en {fase.nombre}? (s/n): ").lower() == 's':
                print(f"Tareas en {fase.nombre}:")
                for i, tarea in enumerate(fase.tareas):
                    print(f"{i+1}. {tarea.descripcion}")
                indices = input("\nIngrese los números de tareas asistidas (separados por comas, o vacío para ninguna): ")
                if indices:
                    seleccionadas = [fase.tareas[int(idx)-1] for idx in indices.split(',') if idx.strip().isdigit() and 1 <= int(idx) <= len(fase.tareas)]
                    herramienta.fases_asistidas[fase] = seleccionadas
        herramientas.append(herramienta)
    
    declaracion = Declaracion()
    texto = declaracion.generarTextoDeclaracion(proyecto, herramientas)

    print(texto)

if __name__ == "__main__":
    simular_declaracion()