from typing import Dict, Any, List
from pydantic import BaseModel


class Skill(BaseModel):
    name: str
    description: str
    keywords: List[str]
    actions: List[str]
    priority: int = 1


EXTRACCION_MINERA_SKILLS = [
    Skill(
        name="operaciones_mineras",
        description="Gestión de operaciones de extracción",
        keywords=["extracción", "perforación", "voladura", "carga", "transporte"],
        actions=[
            "planificar_extraccion",
            "controlar_produccion",
            "optimizar_operaciones",
        ],
    ),
    Skill(
        name="seguridad_minera",
        description="Protocolos de seguridad en minería",
        keywords=["seguridad", "accidente", "EPP", "emergencia", "rescate"],
        actions=["aplicar_protocolos", "investigar_incidentes", "capacitar_personal"],
    ),
    Skill(
        name="mantenimiento_equipos",
        description="Mantenimiento de equipos mineros",
        keywords=["mantenimiento", "reparación", "equipo", "maquinaria"],
        actions=[
            "programar_mantenimiento",
            "diagnosticar_fallas",
            "supervisar_reparaciones",
        ],
    ),
]

FUNDICION_SKILLS = [
    Skill(
        name="procesos_fundicion",
        description="Procesos de fundición de metales",
        keywords=["fundir", "fusión", "colada", "crisol", "horno"],
        actions=["controlar_temperatura", "gestionar_fusión", "monitorear_calidad"],
    ),
    Skill(
        name="control_calidad",
        description="Control de calidad en fundición",
        keywords=["calidad", "análisis", "muestra", "ensayo"],
        actions=["verificar_composición", "inspeccionar_lingotes", "generar_reportes"],
    ),
    Skill(
        name="gestion_hornos",
        description="Gestión de hornos y crisoles",
        keywords=["horno", "crisol", "temperatura", "consumo"],
        actions=["optimizar_consumo", "mantener_equipos", "controlar_emisiones"],
    ),
]

RRHH_SKILLS = [
    Skill(
        name="admin_personal",
        description="Administración de personal",
        keywords=["nomina", "asistencia", "permiso", "vacaciones"],
        actions=["gestionar_nomina", "controlar_asistencia", "procesar_permisos"],
    ),
    Skill(
        name="relaciones_laborales",
        description="Relaciones laborales",
        keywords=["sindicato", "convenio", "negociación", "conflicto"],
        actions=["negociar_convenios", "gestionar_conflictos", "asesorar_gerencia"],
    ),
    Skill(
        name="capacitacion",
        description="Capacitación y desarrollo",
        keywords=["capacitación", "entrenamiento", "desarrollo", "competencias"],
        actions=[
            "planificar_capacitacion",
            "evaluar_programas",
            "gestionar_certificaciones",
        ],
    ),
]

SELECCION_SKILLS = [
    Skill(
        name="reclutamiento",
        description="Reclutamiento de personal",
        keywords=["reclutar", "vacante", "convocatoria", "entrevista"],
        actions=["publicar_vacantes", "filtrar_candidatos", "agendar_entrevistas"],
    ),
    Skill(
        name="evaluacion_psicologica",
        description="Evaluación psicológica de candidatos",
        keywords=["psicológico", "test", "entrevista", "perfil"],
        actions=["aplicar_test", "evaluar_resultados", "recomendar_candidato"],
    ),
    Skill(
        name="entrevistas_tecnicas",
        description="Entrevistas técnicas",
        keywords=["técnico", "competencias", "experiencia"],
        actions=[
            "preparar_entrevista",
            "evaluar_conocimiento",
            "verificar_referencias",
        ],
    ),
]

MATERIAS_PRIMAS_SKILLS = [
    Skill(
        name="abastecimiento",
        description="Abastecimiento de materiales",
        keywords=["compra", "proveedor", "orden", "entrega"],
        actions=["gestionar_compras", "evaluar_proveedores", "negociar_precios"],
    ),
    Skill(
        name="gestion_inventarios",
        description="Gestión de inventarios",
        keywords=["inventario", "stock", "almacén", "reposición"],
        actions=["controlar_stock", "optimizar_inventario", "generar_reportes"],
    ),
    Skill(
        name="control_calidad_insumos",
        description="Control de calidad de insumos",
        keywords=["inspección", "rechazo", "conforme", "muestra"],
        actions=["inspeccionar_materiales", "generar_informes", "gestionar_reclamos"],
    ),
]

FINANZAS_SKILLS = [
    Skill(
        name="contabilidad",
        description="Contabilidad general",
        keywords=["asiento", "balance", "estado", "cuenta"],
        actions=["registrar_transacciones", "generar_estados", "conciliar_cuentas"],
    ),
    Skill(
        name="analisis_financiero",
        description="Análisis financiero",
        keywords=["análisis", "ratio", "indicador", "rentabilidad"],
        actions=["calcular_indicadores", "elaborar_reportes", "recomendar_acciones"],
    ),
    Skill(
        name="presupuestos",
        description="Gestión de presupuestos",
        keywords=["presupuesto", "ejecución", "variación", "forecast"],
        actions=["elaborar_presupuesto", "controlar_ejecución", "analizar_variaciones"],
    ),
]

LEGAL_SKILLS = [
    Skill(
        name="contratos",
        description="Gestión de contratos",
        keywords=["contrato", "cláusula", "firmar", "renovar"],
        actions=["redactar_contratos", "revisar_cláusulas", "gestionar_firmas"],
    ),
    Skill(
        name="cumplimiento",
        description="Cumplimiento normativo",
        keywords=["norma", "regulación", "cumplir", "sanción"],
        actions=[
            "monitorear_normativa",
            "implementar_controles",
            "gestionar_auditorias",
        ],
    ),
    Skill(
        name="litigios",
        description="Gestión de litigios",
        keywords=["demanda", "proceso", "juicio", "sentencia"],
        actions=["evaluar_claims", "coordinar_abogados", "gestionar_sentencias"],
    ),
]

PROCESAMIENTO_SKILLS = [
    Skill(
        name="concentracion",
        description="Procesos de concentración",
        keywords=["concentrado", "mineral", "recuperación", "rendimiento"],
        actions=["optimizar_proceso", "controlar_recuperacion", "ajustar_parametros"],
    ),
    Skill(
        name="flotacion",
        description="Procesos de flotación",
        keywords=["flotación", "espuma", "reactivo", "celda"],
        actions=["dosificar_reactivos", "controlar_espuma", "monitorear_flujo"],
    ),
    Skill(
        name="lixiviacion",
        description="Procesos de lixiviación",
        keywords=["lixiviación", "cianuro", "ácido", "disolución"],
        actions=["controlar_dosificacion", "monitorear_pH", "gestionar_ripios"],
    ),
]

EXPORTACION_SKILLS = [
    Skill(
        name="logistica_exportacion",
        description="Logística de exportación",
        keywords=["embarque", "transporte", "contenedor", "flete"],
        actions=["coordinar_embarques", "gestionar_transporte", "controlar_entregas"],
    ),
    Skill(
        name="aduanas",
        description="Trámites aduaneros",
        keywords=["aduana", "desaduanaje", "importación", "exportación"],
        actions=["gestionar_doctos", "tramitar_aduanas", "verificar_aranceles"],
    ),
    Skill(
        name="documentacion",
        description="Documentación de exportación",
        keywords=["documento", "certificado", "factura", "packing"],
        actions=["preparar_documentos", "certificar_productos", "archivar_expedientes"],
    ),
]

ALL_SKILLS = {
    "extraccion_minera": EXTRACCION_MINERA_SKILLS,
    "fundicion": FUNDICION_SKILLS,
    "recursos_humanos": RRHH_SKILLS,
    "seleccion_personal": SELECCION_SKILLS,
    "materias_primas": MATERIAS_PRIMAS_SKILLS,
    "finanzas": FINANZAS_SKILLS,
    "legal": LEGAL_SKILLS,
    "procesamiento": PROCESAMIENTO_SKILLS,
    "exportacion": EXPORTACION_SKILLS,
}


def get_skills_for_department(department: str) -> List[Skill]:
    return ALL_SKILLS.get(department, [])
