from typing import Dict, List, Any
from pydantic import BaseModel
from datetime import datetime


class Rule(BaseModel):
    id: str
    name: str
    description: str
    department: str
    keywords: List[str]
    priority: int = 1
    is_active: bool = True
    created_at: str = ""
    updated_at: str = ""

    def __init__(self, **data):
        if not data.get("created_at"):
            data["created_at"] = datetime.now().isoformat()
        if not data.get("updated_at"):
            data["updated_at"] = datetime.now().isoformat()
        super().__init__(**data)


class RulesRegistry:
    def __init__(self):
        self.rules: Dict[str, Rule] = {}
        self._load_default_rules()

    def _load_default_rules(self):
        default_rules = [
            Rule(
                id="DGM_2016",
                name="Dirección General de Minería 2016",
                description="Reglamento de Actividades de Exploración, Explotación y Beneficio de Recursos Minerales",
                department="extraccion_minera",
                keywords=[
                    "exploración",
                    "explotación",
                    "beneficio",
                    "recursos",
                    "minerales",
                ],
                priority=1,
            ),
            Rule(
                id="DS_023_2017_EM",
                name="Decreto Supremo 023-2017-EM",
                description="Reglamento de Seguridad y Salud Ocupacional en Minería",
                department="extraccion_minera",
                keywords=["seguridad", "salud", "ocupacional", "minería", "EPP"],
                priority=1,
            ),
            Rule(
                id="ISO_45001",
                name="ISO 45001:2018",
                description="Sistemas de gestión de la seguridad y salud en el trabajo",
                department="extraccion_minera",
                keywords=["seguridad", "salud", "trabajo", "ISO", "SST"],
                priority=2,
            ),
            Rule(
                id="ISO_9001",
                name="ISO 9001:2015",
                description="Sistemas de gestión de la calidad",
                department="fundicion",
                keywords=["calidad", "ISO", "gestión", "procesos"],
                priority=1,
            ),
            Rule(
                id="normativa_ambiental",
                name="Normativa Ambiental Minera",
                description="Reglamento de Protección Ambiental para Actividades Mineras",
                department="fundicion",
                keywords=["ambiental", "emisiones", "residuos", "contaminación"],
                priority=1,
            ),
            Rule(
                id="estandares_lingotes",
                name="Estándares de Lingotes",
                description="Especificaciones técnicas para lingotes de oro y plata",
                department="fundicion",
                keywords=["lingotes", "oro", "plata", "pureza", "peso"],
                priority=1,
            ),
            Rule(
                id="LGMPT",
                name="Ley General de Minería del Perú",
                description="Texto Único Ordenado de la Ley General de Minería",
                department="recursos_humanos",
                keywords=["minería", "ley", "trabajador", "derechos"],
                priority=1,
            ),
            Rule(
                id="LSS",
                name="Ley de Seguridad y Salud",
                description="Ley de Seguridad y Salud en el Trabajo",
                department="recursos_humanos",
                keywords=["seguridad", "salud", "trabajo", " Ley 29783"],
                priority=1,
            ),
            Rule(
                id="reglamento_interno",
                name="Reglamento Interno de Trabajo",
                description="Normas internas de la empresa para relaciones laborales",
                department="recursos_humanos",
                keywords=["reglamento", "trabajo", "normas", "empresa"],
                priority=2,
            ),
            Rule(
                id="politica_seleccion",
                name="Política de Selección de Personal",
                description="Procedimientos para reclutamiento y selección",
                department="seleccion_personal",
                keywords=["selección", "reclutamiento", "candidato", "entrevista"],
                priority=1,
            ),
            Rule(
                id="codigo_conducta",
                name="Código de Conducta",
                description="Código de ética y conducta profesional",
                department="seleccion_personal",
                keywords=["ética", "conducta", "profesional", "empresa"],
                priority=1,
            ),
            Rule(
                id="procedimiento_compras",
                name="Procedimiento de Compras",
                description="Normas para adquisición de bienes y servicios",
                department="materias_primas",
                keywords=["compras", "proveedor", "adquisición", "bienes"],
                priority=1,
            ),
            Rule(
                id="ISO_9001_mp",
                name="ISO 9001:2015",
                description="Sistema de gestión de calidad para materias primas",
                department="materias_primas",
                keywords=["calidad", "ISO", "materias", "primas"],
                priority=2,
            ),
            Rule(
                id="NIC_NIIF",
                name="Normas Internacionales de Contabilidad",
                description="Estándares contables internacionales",
                department="finanzas",
                keywords=["contabilidad", "NIC", "NIIF", "estándares"],
                priority=1,
            ),
            Rule(
                id="ley_tributaria",
                name="Ley Tributaria Peruana",
                description="Normativa de impuestos y obligaciones tributarias",
                department="finanzas",
                keywords=["impuesto", "tributos", "SUNAT", "renta"],
                priority=1,
            ),
            Rule(
                id="Codigo_Mineria",
                name="Código de Minería",
                description="Código de minería y Actividades extractivas",
                department="legal",
                keywords=["minería", "código", "recursos", "extracción"],
                priority=1,
            ),
            Rule(
                id="Ley_General_Mineria",
                name="Ley General de Minería",
                description="Marco legal de la actividad minera en Perú",
                department="legal",
                keywords=["minería", "ley", "actividad", "régimen"],
                priority=1,
            ),
            Rule(
                id="reglamentos_sem",
                name="Reglamentos SEM",
                description="Superintendencia delducción y Empresas Mineras",
                department="legal",
                keywords=["SEM", "reglamento", "superintendencia", "control"],
                priority=2,
            ),
            Rule(
                id="ISO_14001",
                name="ISO 14001:2015",
                description="Sistema de gestión ambiental",
                department="procesamiento",
                keywords=["ambiental", "ISO", "gestión", "residuos"],
                priority=1,
            ),
            Rule(
                id="procedimientos_procesamiento",
                name="Procedimientos de Procesamiento",
                description="Protocolos técnicos para concentración y procesamiento",
                department="procesamiento",
                keywords=["procesamiento", "concentración", "flotación", "protocolo"],
                priority=1,
            ),
            Rule(
                id="ley_aduanas",
                name="Ley de Aduanas",
                description="Ley General de Aduanas y Regulaciones de Importación/Exportación",
                department="exportacion",
                keywords=["aduana", "importación", "exportación", "derechos"],
                priority=1,
            ),
            Rule(
                id="incoterms_2020",
                name="Incoterms 2020",
                description="Términos internacionales de comercio",
                department="exportacion",
                keywords=["incoterms", "comercio", "FOB", "CIF", "exportación"],
                priority=1,
            ),
            Rule(
                id="reglamento_exportacion",
                name="Reglamento de Exportación de Minerales",
                description="Normativa para exportación de productos mineros",
                department="exportacion",
                keywords=["exportación", "minerales", "productos", "reglamento"],
                priority=1,
            ),
        ]

        for rule in default_rules:
            self.rules[rule.id] = rule

    def get_rule(self, rule_id: str) -> Rule:
        return self.rules.get(rule_id)

    def get_rules_by_department(self, department: str) -> List[Rule]:
        return [rule for rule in self.rules.values() if rule.department == department]

    def get_all_rules(self) -> List[Rule]:
        return list(self.rules.values())

    def add_rule(self, rule: Rule):
        self.rules[rule.id] = rule

    def remove_rule(self, rule_id: str):
        if rule_id in self.rules:
            del self.rules[rule_id]

    def get_rules_by_keyword(self, keyword: str) -> List[Rule]:
        keyword_lower = keyword.lower()
        return [
            rule
            for rule in self.rules.values()
            if any(keyword_lower in k.lower() for k in rule.keywords)
        ]


rules_registry = RulesRegistry()
