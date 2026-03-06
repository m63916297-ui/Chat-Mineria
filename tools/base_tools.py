from typing import Type
from pydantic import BaseModel, Field
from langchain_core.tools import BaseTool
from loguru import logger


class DocumentSearchInput(BaseModel):
    query: str = Field(description="Búsqueda a realizar en documentos")
    department: str = Field(description="Departamento o área para filtrar")
    document_type: str = Field(
        default="all",
        description="Tipo de documento: procedimiento, norma, especificación",
    )


class DocumentSearchTool(BaseTool):
    name: str = "document_search"
    description: str = "Busca procedimientos operativos, normativas vigentes y especificaciones técnicas en la base de conocimiento"
    args_schema: Type[BaseModel] = DocumentSearchInput

    def _run(self, query: str, department: str, document_type: str = "all") -> str:
        logger.info(
            f"Searching documents: query={query}, dept={department}, type={document_type}"
        )
        return (
            f"Resultados de búsqueda para '{query}' en {department} ({document_type})"
        )


class ProcedureInput(BaseModel):
    procedure_name: str = Field(description="Nombre del procedimiento operativo")
    context: str = Field(description="Contexto o situación específica")


class ProcedureTool(BaseTool):
    name: str = "get_procedure"
    description: str = (
        "Obtiene procedimientos operativos estándar para actividades mineras"
    )
    args_schema: Type[BaseModel] = ProcedureInput

    def _run(self, procedure_name: str, context: str) -> str:
        logger.info(f"Getting procedure: {procedure_name}")
        return f"Procedimiento: {procedure_name}\nContexto: {context}\nPasos estándar aplicables..."


class NormativaInput(BaseModel):
    topic: str = Field(description="Tema normativo a consultar")
    country: str = Field(default="Perú", description="País para normativa específica")


class NormativaTool(BaseTool):
    name: str = "check_normativa"
    description: str = "Consulta normativas vigentes aplicables a la industria minera"
    args_schema: Type[BaseModel] = NormativaInput

    def _run(self, topic: str, country: str = "Perú") -> str:
        logger.info(f"Checking normativa: {topic} for {country}")
        return f"Normativa vigente para {topic} en {country}: [reglamentos aplicables]"


class TechSpecInput(BaseModel):
    product_name: str = Field(description="Nombre del producto o material")
    specification_type: str = Field(
        default="general",
        description="Tipo de especificación: calidad, seguridad, ambiental",
    )


class TechSpecTool(BaseTool):
    name: str = "get_technical_spec"
    description: str = "Obtiene especificaciones técnicas de productos y materiales"
    args_schema: Type[BaseModel] = TechSpecInput

    def _run(self, product_name: str, specification_type: str = "general") -> str:
        logger.info(f"Getting specs for: {product_name}")
        return f"Especificaciones técnicas para {product_name} (tipo: {specification_type})"


class DepartmentRouterInput(BaseModel):
    query: str = Field(description="Consulta del usuario")
    context: str = Field(default="", description="Contexto adicional")


class DepartmentRouterTool(BaseTool):
    name: str = "route_to_department"
    description: str = (
        "Enruta consultas al departamento apropiado basado en el contenido"
    )
    args_schema: Type[BaseModel] = DepartmentRouterInput

    def _run(self, query: str, context: str = "") -> str:
        keywords = query.lower()
        if any(
            k in keywords for k in ["extracción", "mina", "operación", "perforación"]
        ):
            return "extraccion_minera"
        elif any(k in keywords for k in ["fundir", "fundición", "crisol", "colada"]):
            return "fundicion"
        elif any(
            k in keywords for k in ["empleado", "contrato", "vacaciones", "nomina"]
        ):
            return "recursos_humanos"
        elif any(
            k in keywords
            for k in ["reclutar", "entrevista", "candidato", "seleccionar"]
        ):
            return "seleccion_personal"
        elif any(k in keywords for k in ["comprar", "proveedor", "insumo", "materia"]):
            return "materias_primas"
        elif any(k in keywords for k in ["presupuesto", "factura", "pago", "contable"]):
            return "finanzas"
        elif any(k in keywords for k in ["legal", "contrato", "demanda", "licencia"]):
            return "legal"
        elif any(
            k in keywords
            for k in ["procesar", "concentrado", "flotacion", "lixiviacion"]
        ):
            return "procesamiento"
        elif any(k in keywords for k in ["exportar", "aduana", "embarque", "lingote"]):
            return "exportacion"
        return "general"


def get_base_tools() -> list[BaseTool]:
    return [
        DocumentSearchTool(),
        ProcedureTool(),
        NormativaTool(),
        TechSpecTool(),
        DepartmentRouterTool(),
    ]
