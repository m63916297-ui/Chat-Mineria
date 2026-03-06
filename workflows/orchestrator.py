from typing import TypedDict, List, Dict, Any, Optional
from enum import Enum
from pydantic import BaseModel


class AgentStatus(str, Enum):
    IDLE = "idle"
    PROCESSING = "processing"
    COMPLETED = "completed"
    ERROR = "error"
    WAITING = "waiting"


class WorkflowNode(str, Enum):
    ROUTER = "router"
    EXTRACCION = "extraccion_minera"
    FUNDICION = "fundicion"
    RECURSOS_HUMANOS = "recursos_humanos"
    SELECCION = "seleccion_personal"
    MATERIAS_PRIMAS = "materias_primas"
    FINANZAS = "finanzas"
    LEGAL = "legal"
    PROCESAMIENTO = "procesamiento"
    EXPORTACION = "exportacion"
    RESPONSE = "response"
    ERROR_HANDLER = "error_handler"


class WorkflowState(TypedDict):
    query: str
    current_agent: Optional[str]
    department: str
    status: AgentStatus
    context: Dict[str, Any]
    messages: List[Dict[str, str]]
    skills_used: List[str]
    rules_applied: List[str]
    response: Optional[str]
    error: Optional[str]
    thread_id: str


class WorkflowConfig(BaseModel):
    name: str
    description: str
    nodes: List[WorkflowNode]
    edges: Dict[str, List[str]]
    timeout: int = 300
    max_retries: int = 3


DEPARTMENT_ROUTING = {
    "extraccion_minera": [
        WorkflowNode.ROUTER,
        WorkflowNode.EXTRACCION,
        WorkflowNode.RESPONSE,
    ],
    "fundicion": [WorkflowNode.ROUTER, WorkflowNode.FUNDICION, WorkflowNode.RESPONSE],
    "recursos_humanos": [
        WorkflowNode.ROUTER,
        WorkflowNode.RECURSOS_HUMANOS,
        WorkflowNode.RESPONSE,
    ],
    "seleccion_personal": [
        WorkflowNode.ROUTER,
        WorkflowNode.SELECCION,
        WorkflowNode.RESPONSE,
    ],
    "materias_primas": [
        WorkflowNode.ROUTER,
        WorkflowNode.MATERIAS_PRIMAS,
        WorkflowNode.RESPONSE,
    ],
    "finanzas": [WorkflowNode.ROUTER, WorkflowNode.FINANZAS, WorkflowNode.RESPONSE],
    "legal": [WorkflowNode.ROUTER, WorkflowNode.LEGAL, WorkflowNode.RESPONSE],
    "procesamiento": [
        WorkflowNode.ROUTER,
        WorkflowNode.PROCESAMIENTO,
        WorkflowNode.RESPONSE,
    ],
    "exportacion": [
        WorkflowNode.ROUTER,
        WorkflowNode.EXPORTACION,
        WorkflowNode.RESPONSE,
    ],
}


class WorkflowOrchestrator:
    def __init__(self, config: WorkflowConfig):
        self.config = config
        self.state: Optional[WorkflowState] = None

    def initialize_state(self, query: str, thread_id: str = "default") -> WorkflowState:
        self.state = WorkflowState(
            query=query,
            current_agent=None,
            department="",
            status=AgentStatus.IDLE,
            context={},
            messages=[],
            skills_used=[],
            rules_applied=[],
            response=None,
            error=None,
            thread_id=thread_id,
        )
        return self.state

    def route_to_department(self, query: str) -> str:
        query_lower = query.lower()

        routing_rules = {
            "extraccion_minera": [
                "extracción",
                "mina",
                "perforación",
                "voladura",
                "operación",
                "carga",
                "transporte",
            ],
            "fundicion": [
                "fundir",
                "fundición",
                "crisol",
                "horno",
                "colada",
                "lingote",
            ],
            "recursos_humanos": [
                "empleado",
                "contrato",
                "vacaciones",
                "nomina",
                "personal",
                "rrhh",
            ],
            "seleccion_personal": [
                "reclutar",
                "entrevista",
                "candidato",
                "seleccionar",
                "contratar",
            ],
            "materias_primas": [
                "comprar",
                "proveedor",
                "insumo",
                "materia",
                "almacén",
                "inventario",
            ],
            "finanzas": [
                "presupuesto",
                "factura",
                "pago",
                "contable",
                "costo",
                "inversión",
            ],
            "legal": ["legal", "contrato", "demanda", "licencia", "permiso", "norma"],
            "procesamiento": [
                "procesar",
                "concentrado",
                "flotacion",
                "lixiviacion",
                "concentración",
            ],
            "exportacion": ["exportar", "aduana", "embarque", "lingote", "importación"],
        }

        for dept, keywords in routing_rules.items():
            if any(keyword in query_lower for keyword in keywords):
                return dept

        return "general"

    def get_workflow_nodes(self, department: str) -> List[WorkflowNode]:
        return DEPARTMENT_ROUTING.get(
            department, [WorkflowNode.ROUTER, WorkflowNode.RESPONSE]
        )

    def should_use_skill(self, query: str, skill_keywords: List[str]) -> bool:
        return any(keyword in query.lower() for keyword in skill_keywords)

    def apply_rules(self, query: str, department: str) -> List[str]:
        department_rules = {
            "extraccion_minera": ["DGM_2016", "DS_023_2017_EM", "ISO_45001"],
            "fundicion": ["ISO_9001", "normativa_ambiental", "estandares_lingotes"],
            "recursos_humanos": ["LGMPT", "LSS", "reglamento_interno"],
            "seleccion_personal": ["politica_seleccion", "codigo_conducta"],
            "materias_primas": ["procedimiento_compras", "ISO_9001"],
            "finanzas": ["NIC_NIIF", "ley_tributaria"],
            "legal": ["Codigo_Mineria", "Ley_General_Mineria"],
            "procesamiento": ["ISO_14001", "procedimientos_procesamiento"],
            "exportacion": ["ley_aduanas", "incoterms_2020"],
        }

        applied_rules = department_rules.get(department, [])
        self.state["rules_applied"] = applied_rules
        return applied_rules

    async def execute_workflow(
        self, query: str, thread_id: str = "default"
    ) -> Dict[str, Any]:
        self.initialize_state(query, thread_id)

        try:
            self.state["status"] = AgentStatus.PROCESSING

            # Step 1: Route to department
            department = self.route_to_department(query)
            self.state["department"] = department
            self.state["current_agent"] = department

            # Step 2: Apply relevant rules
            self.apply_rules(query, department)

            # Step 3: Get workflow nodes
            nodes = self.get_workflow_nodes(department)

            # Step 4: Execute workflow (in production, this would call actual agents)
            self.state["messages"].append(
                {
                    "role": "system",
                    "content": f"Routing query to {department} department",
                }
            )

            # Return workflow state
            self.state["status"] = AgentStatus.COMPLETED

            return {
                "status": "success",
                "department": department,
                "workflow_nodes": [n.value for n in nodes],
                "rules_applied": self.state["rules_applied"],
                "state": dict(self.state),
            }

        except Exception as e:
            self.state["status"] = AgentStatus.ERROR
            self.state["error"] = str(e)
            return {
                "status": "error",
                "error": str(e),
                "state": dict(self.state),
            }

    def get_workflow_status(self) -> Dict[str, Any]:
        if not self.state:
            return {"status": "not_initialized"}

        return {
            "current_agent": self.state["current_agent"],
            "department": self.state["department"],
            "status": self.state["status"].value,
            "skills_used": self.state["skills_used"],
            "rules_applied": self.state["rules_applied"],
        }
