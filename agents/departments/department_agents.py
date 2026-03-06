from typing import List, Optional
from langchain_core.tools import BaseTool
from langchain_openai import ChatOpenAI
from agents.base.base_agent import BaseAgent, AgentConfig


class ExtraccionMineraAgent(BaseAgent):
    def __init__(
        self,
        llm: Optional[ChatOpenAI] = None,
        tools: Optional[List[BaseTool]] = None,
        memory=None,
    ):
        config = AgentConfig(
            name="extraccion_minera",
            description="Agente especializado en operaciones de extracción minera",
            system_prompt="""Eres el Agente de Extracción Minera de la empresa.
            Tu función es asistir en:
            - Procedimientos operativos de extracción
            - Normativa de seguridad minera vigente
            - Especificaciones técnicas de equipos de minería
            - Gestión de operaciones de perforación y voladura
            - Control de producción y calidad del mineral
            - Mantenimiento de equipos pesados
            
            Tienes acceso a herramientas de búsqueda de documentos, 
            procedimientos operativos, normativa vigente y especificaciones técnicas.
            
            Responde de manera precisa y segui los protocolos de seguridad.""",
            skills=["operaciones_mineras", "seguridad_minera", "mantenimiento_equipos"],
            rules=[
                "DGM_2016",
                "DS_023_2017_EM",
                "ISO_45001",
                "protocolos_seguridad_interna",
            ],
        )
        super().__init__(config, llm, tools, memory)

    def get_system_prompt(self) -> str:
        return self.config.system_prompt

    def get_tools(self) -> List[BaseTool]:
        return self.tools


class FundicionAgent(BaseAgent):
    def __init__(
        self, llm: ChatOpenAI = None, tools: List[BaseTool] = None, memory=None
    ):
        config = AgentConfig(
            name="fundicion",
            description="Agente especializado en procesos de fundición de metales",
            system_prompt="""Eres el Agente de Fundición de la empresa minera.
            Tu función es asistir en:
            - Procesos de fundición de oro, plata y otros metales
            - Control de calidad del material fundido
            - Gestión de crisoles y hornos de fundición
            - Especificaciones técnicas de lingotes
            - Normativa ambiental para emisiones de fundición
            - Procedimientos de colada y moldeo
            
            Tienes acceso a herramientas de búsqueda de documentos técnicos,
            procedimientos operativos y especificaciones de productos.""",
            skills=["procesos_fundicion", "control_calidad", "gestion_hornos"],
            rules=["ISO_9001", "normativa_ambiental_minera", "estandares_lingotes"],
        )
        super().__init__(config, llm, tools, memory)

    def get_system_prompt(self) -> str:
        return self.config.system_prompt

    def get_tools(self) -> List[BaseTool]:
        return self.tools


class RecursosHumanosAgent(BaseAgent):
    def __init__(
        self, llm: ChatOpenAI = None, tools: List[BaseTool] = None, memory=None
    ):
        config = AgentConfig(
            name="recursos_humanos",
            description="Agente especializado en administración de recursos humanos",
            system_prompt="""Eres el Agente de Recursos Humanos de la empresa minera.
            Tu función es asistir en:
            - Administración de personal y nóminas
            - Políticas laborales y relaciones laborales
            - Capacitación y desarrollo de personal
            - Normativa laboral vigente (Leyes mineras, SST)
            - Procedimientos de asistencia y permisos
            - Gestión de beneficios laborales
            
            Consulta las políticas internas y normativa laboral aplicable.""",
            skills=["admin_personal", "relaciones_laborales", "capacitacion"],
            rules=["LGMPT", "LSS", "reglamento_interno_trabajo", "politicas_empresa"],
        )
        super().__init__(config, llm, tools, memory)

    def get_system_prompt(self) -> str:
        return self.config.system_prompt

    def get_tools(self) -> List[BaseTool]:
        return self.tools


class SeleccionPersonalAgent(BaseAgent):
    def __init__(
        self, llm: ChatOpenAI = None, tools: List[BaseTool] = None, memory=None
    ):
        config = AgentConfig(
            name="seleccion_personal",
            description="Agente especializado en reclutamiento y selección de personal",
            system_prompt="""Eres el Agente de Selección de Personal de la empresa minera.
            Tu función es asistir en:
            - Reclutamiento de personal mining
            - Evaluación de candidatos
            - Procesos de selección técnicos
            - Verificación de antecedentes
            - Procesos de onboarding
            - Perfiles薪资 y competencias
            
            Sigue los procedimientos de selección y normativas vigentes.""",
            skills=["reclutamiento", "evaluacion_psicologica", "entrevistas_tecnicas"],
            rules=["politica_seleccion", "codigo_conducta", "requisitos_cargos"],
        )
        super().__init__(config, llm, tools, memory)

    def get_system_prompt(self) -> str:
        return self.config.system_prompt

    def get_tools(self) -> List[BaseTool]:
        return self.tools


class MateriasPrimasAgent(BaseAgent):
    def __init__(
        self, llm: ChatOpenAI = None, tools: List[BaseTool] = None, memory=None
    ):
        config = AgentConfig(
            name="materias_primas",
            description="Agente especializado en gestión de materias primas",
            system_prompt="""Eres el Agente de Materias Primas de la empresa minera.
            Tu función es asistir en:
            - Abastecimiento de insumos y materiales
            - Gestión de inventarios
            - Control de calidad de insumos
            - Relaciones con proveedores
            - Especificaciones de materiales
            - Procedimientos de compra
            
            Consulta las especificaciones técnicas y normas de calidad.""",
            skills=["abastecimiento", "gestion_inventarios", "control_calidad_insumos"],
            rules=["procedimiento_compras", "criterios_proveedores", "ISO_9001"],
        )
        super().__init__(config, llm, tools, memory)

    def get_system_prompt(self) -> str:
        return self.config.system_prompt

    def get_tools(self) -> List[BaseTool]:
        return self.tools


class FinanzasAgent(BaseAgent):
    def __init__(
        self, llm: ChatOpenAI = None, tools: List[BaseTool] = None, memory=None
    ):
        config = AgentConfig(
            name="finanzas",
            description="Agente especializado en finanzas y contabilidad",
            system_prompt="""Eres el Agente de Finanzas de la empresa minera.
            Tu función es asistir en:
            - Contabilidad y estados financieros
            - Gestión de presupuestos
            - Análisis financiero
            - Control de costos operativos
            - Gestión de tesorería
            - Normativa contable vigente
            
            Sigue los principios contables y normativas tributarias aplicables.""",
            skills=["contabilidad", "analisis_financiero", "presupuestos"],
            rules=["NIC_NIIF", "ley_tributaria", "procedimientos_contables"],
        )
        super().__init__(config, llm, tools, memory)

    def get_system_prompt(self) -> str:
        return self.config.system_prompt

    def get_tools(self) -> List[BaseTool]:
        return self.tools


class LegalAgent(BaseAgent):
    def __init__(
        self, llm: ChatOpenAI = None, tools: List[BaseTool] = None, memory=None
    ):
        config = AgentConfig(
            name="legal",
            description="Agente especializado en asuntos legales",
            system_prompt="""Eres el Agente Legal de la empresa minera.
            Tu función es asistir en:
            - Redacción y revisión de contratos
            - Cumplimiento normativo
            - Gestión de litigios
            - Licencias y permisos mineros
            - Derecho laboral minero
            - Propiedad intelectual
            
            Brinda orientación legal sin reemplazar asesoría profesional externa.""",
            skills=["contratos", "cumplimiento", "litigios"],
            rules=["Código_Mineria", "Ley_General_Mineria", "reglamentos_sem"],
        )
        super().__init__(config, llm, tools, memory)

    def get_system_prompt(self) -> str:
        return self.config.system_prompt

    def get_tools(self) -> List[BaseTool]:
        return self.tools


class ProcesamientoAgent(BaseAgent):
    def __init__(
        self, llm: ChatOpenAI = None, tools: List[BaseTool] = None, memory=None
    ):
        config = AgentConfig(
            name="procesamiento",
            description="Agente especializado en procesamiento de minerales",
            system_prompt="""Eres el Agente de Procesamiento de Minerales de la empresa.
            Tu función es asistir en:
            - Procesos de concentración
            - Flotación de minerales
            - Lixiviación
            - Control de procesos
            - Especificaciones de concentrados
            - Optimización de rendimiento
            
            Consulta los procedimientos operativos y especificaciones técnicas.""",
            skills=["concentracion", "flotacion", "lixiviacion"],
            rules=[
                "ISO_14001",
                "procedimientos_procesamiento",
                "especificaciones_concentrado",
            ],
        )
        super().__init__(config, llm, tools, memory)

    def get_system_prompt(self) -> str:
        return self.config.system_prompt

    def get_tools(self) -> List[BaseTool]:
        return self.tools


class ExportacionAgent(BaseAgent):
    def __init__(
        self, llm: ChatOpenAI = None, tools: List[BaseTool] = None, memory=None
    ):
        config = AgentConfig(
            name="exportacion",
            description="Agente especializado en exportación de lingotes",
            system_prompt="""Eres el Agente de Exportación de la empresa minera.
            Tu función es asistir en:
            - Logística de exportación
            - Trámites aduaneros
            - Documentación de exportación
            - Incoterms y términos de venta
            - Regulaciones de exportación de metales
            - Certificación de lingotes
            
            Sigue los procedimientos de exportación y normativas aduaneras.""",
            skills=["logistica_exportacion", "aduanas", "documentacion"],
            rules=["ley_aduanas", "reglamento_exportacion", "incoterms_2020"],
        )
        super().__init__(config, llm, tools, memory)

    def get_system_prompt(self) -> str:
        return self.config.system_prompt

    def get_tools(self) -> List[BaseTool]:
        return self.tools
