#-*- coding: utf-8 -*-

from datetime import datetime

class Declaracion:
    def generarTextoDeclaracion(self, proyecto, herramientas):
        # Fecha en formato largo en español
        meses = [
            "enero", "febrero", "marzo", "abril", "mayo", "junio",
            "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"
        ]
        hoy = datetime.now()
        fecha = f"{hoy.day} de {meses[hoy.month-1]} de {hoy.year}"

        # Equipo
        equipo = ""
        for miembro in proyecto.miembros:
            equipo += f"• {miembro['nombre']} - {miembro['rol']}\n"

        # Herramientas
        herramientas_txt = ""
        for h in herramientas:
            herramientas_txt += f"• {h.nombre} {h.version}\n"

        # Delegación de tareas por fase
        fases_usadas = set()
        for h in herramientas:
            fases_usadas.update(h.fases_asistidas.keys())
        fases_usadas = sorted(fases_usadas, key=lambda f: f.nombre)

        tareas_por_fase = ""
        for fase in fases_usadas:
            tareas_fase = []
            for h in herramientas:
                if fase in h.fases_asistidas:
                    tareas_fase.extend([t.descripcion for t in h.fases_asistidas[fase]])
            if tareas_fase:
                tareas_fase = list(dict.fromkeys(tareas_fase))  # Elimina duplicados
                tareas_por_fase += f"\nFASE: {fase.nombre.upper()}\n"
                for tarea in tareas_fase:
                    tareas_por_fase += f"  ✓ {tarea}\n"

        texto = (
            "═══════════════════════════════════════════════════════════\n"
            "        DECLARACIÓN DE USO DE IA GENERATIVA\n"
            "           EN PROYECTO DE SOFTWARE\n"
            "═══════════════════════════════════════════════════════════\n\n"
            f"Fecha de Generación: {fecha}\n\n"
            "─────────────────────────────────────────────────────────\n"
            "1. INFORMACIÓN DEL PROYECTO\n"
            "─────────────────────────────────────────────────────────\n\n"
            f"Proyecto: {proyecto.titulo}\n"
            f"Líder del Proyecto: {proyecto.lider}\n"
            f"Metodología: {proyecto.metodologia}\n\n"
            "─────────────────────────────────────────────────────────\n"
            "2. EQUIPO DE DESARROLLO\n"
            "─────────────────────────────────────────────────────────\n\n"
            f"{equipo}\n"
            "─────────────────────────────────────────────────────────\n"
            "3. HERRAMIENTAS DE IA GENERATIVA UTILIZADAS\n"
            "─────────────────────────────────────────────────────────\n\n"
            f"{herramientas_txt}\n"
            "─────────────────────────────────────────────────────────\n"
            "4. DELEGACIÓN DE TAREAS POR FASE DEL SDLC\n"
            "─────────────────────────────────────────────────────────\n"
            f"{tareas_por_fase}\n"
            "─────────────────────────────────────────────────────────\n"
            "5. DECLARACIÓN DE TRANSPARENCIA\n"
            "─────────────────────────────────────────────────────────\n\n"
            f"El equipo de desarrollo declara que las herramientas de \n"
            f"inteligencia artificial generativa especificadas en este \n"
            f"documento fueron utilizadas como asistentes en las tareas \n"
            f"indicadas durante el desarrollo del proyecto \"{proyecto.titulo}\".\n\n"
            "Todas las salidas generadas por IA fueron revisadas, \n"
            "validadas y, cuando fue necesario, modificadas por los \n"
            "miembros del equipo para asegurar su calidad, precisión \n"
            "y alineación con los objetivos del proyecto.\n\n"
            "La responsabilidad final del contenido y decisiones del \n"
            "proyecto recae en el equipo humano de desarrollo.\n"
        )
        return texto

    def exportarDeclaracion(self, ):
        pass
