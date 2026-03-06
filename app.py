import streamlit as st
import os
import json
import yaml
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

# Configuración de la página
st.set_page_config(
    page_title="Agentes IA - Empresa Minera",
    page_icon="⛏️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Paths
BASE_DIR = Path(__file__).parent
PROMPTS_DIR = BASE_DIR / "data" / "prompts"
CONFIG_FILE = BASE_DIR / "config" / "config.yaml"


# Cargar configuración
def load_config() -> Dict:
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, "r") as f:
            return yaml.safe_load(f)
    return {}


# Estilos CSS personalizados
st.markdown(
    """
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E3A5F;
        text-align: center;
        padding: 1rem;
        border-bottom: 3px solid #F7931E;
    }
    .department-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        margin: 0.5rem 0;
    }
    .skill-tag {
        background-color: #F7931E;
        color: white;
        padding: 0.2rem 0.6rem;
        border-radius: 15px;
        font-size: 0.8rem;
        margin: 0.2rem;
        display: inline-block;
    }
    .rule-tag {
        background-color: #1E3A5F;
        color: white;
        padding: 0.2rem 0.6rem;
        border-radius: 15px;
        font-size: 0.8rem;
        margin: 0.2rem;
        display: inline-block;
    }
    .response-box {
        background-color: #f0f2f6;
        border-left: 4px solid #F7931E;
        padding: 1rem;
        border-radius: 5px;
        margin-top: 1rem;
    }
    .example-prompt {
        background-color: #e8f4f8;
        padding: 0.8rem;
        border-radius: 8px;
        border: 1px solid #b8d4e3;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.3s;
    }
    .example-prompt:hover {
        background-color: #d0e8f0;
        transform: translateX(5px);
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        text-align: center;
    }
    .sidebar-section {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
    div.stButton > button {
        background: linear-gradient(135deg, #F7931E 0%, #E8820E 100%);
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        font-weight: bold;
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #E8820E 0%, #D67100 100%);
    }
</style>
""",
    unsafe_allow_html=True,
)

# Departamento info
DEPARTMENTS = {
    "extraccion_minera": {
        "name": "Extracción Minera",
        "icon": "⛏️",
        "color": "#2E7D32",
        "description": "Operaciones de extracción, perforación y voladura",
        "skills": ["operaciones_mineras", "seguridad_minera", "mantenimiento_equipos"],
        "rules": ["DGM_2016", "DS_023_2017_EM", "ISO_45001"],
    },
    "fundicion": {
        "name": "Fundición",
        "icon": "🔥",
        "color": "#D84315",
        "description": "Procesos de fundición de metales y lingotes",
        "skills": ["procesos_fundicion", "control_calidad", "gestion_hornos"],
        "rules": ["ISO_9001", "normativa_ambiental", "estandares_lingotes"],
    },
    "recursos_humanos": {
        "name": "Recursos Humanos",
        "icon": "👥",
        "color": "#1565C0",
        "description": "Administración de personal y relaciones laborales",
        "skills": ["admin_personal", "relaciones_laborales", "capacitacion"],
        "rules": ["LGMPT", "LSS", "reglamento_interno"],
    },
    "seleccion_personal": {
        "name": "Selección de Personal",
        "icon": "📋",
        "color": "#7B1FA2",
        "description": "Reclutamiento y evaluación de candidatos",
        "skills": ["reclutamiento", "evaluacion_psicologica", "entrevistas_tecnicas"],
        "rules": ["politica_seleccion", "codigo_conducta"],
    },
    "materias_primas": {
        "name": "Materias Primas",
        "icon": "📦",
        "color": "#00838F",
        "description": "Abastecimiento y gestión de inventarios",
        "skills": ["abastecimiento", "gestion_inventarios", "control_calidad_insumos"],
        "rules": ["procedimiento_compras", "ISO_9001"],
    },
    "finanzas": {
        "name": "Finanzas",
        "icon": "💰",
        "color": "#FFD700",
        "description": "Contabilidad, presupuestos y análisis financiero",
        "skills": ["contabilidad", "analisis_financiero", "presupuestos"],
        "rules": ["NIC_NIIF", "ley_tributaria"],
    },
    "legal": {
        "name": "Legal",
        "icon": "⚖️",
        "color": "#37474F",
        "description": "Asuntos legales y cumplimiento normativo",
        "skills": ["contratos", "cumplimiento", "litigios"],
        "rules": ["Codigo_Mineria", "Ley_General_Mineria"],
    },
    "procesamiento": {
        "name": "Procesamiento",
        "icon": "⚙️",
        "color": "#5D4037",
        "description": "Concentración, flotación y lixiviación",
        "skills": ["concentracion", "flotacion", "lixiviacion"],
        "rules": ["ISO_14001", "procedimientos_procesamiento"],
    },
    "exportacion": {
        "name": "Exportación",
        "icon": "🚢",
        "color": "#0277BD",
        "description": "Logística y trámites de exportación",
        "skills": ["logistica_exportacion", "aduanas", "documentacion"],
        "rules": ["ley_aduanas", "incoterms_2020"],
    },
}

# Prompts de ejemplo por departamento
DEFAULT_PROMPTS = {
    "extraccion_minera": [
        "Cuál es el procedimiento operativo para perforación en mina subterránea?",
        "Cuáles son los requisitos de seguridad para trabajos en altura?",
        "Describe el protocolo de emergencia por derrumbe",
        "Cuál es la normativa vigente para almacenamiento de explosivos?",
        "Procedimiento para mantenimiento de equipos de carga",
    ],
    "fundicion": [
        "Especificaciones técnicas para lingotes de oro 999.9",
        "Parámetros óptimos de temperatura para fundición de plata",
        "Protocolo de control de calidad del material fundido",
        "Normativa ambiental para emisiones de hornos de fundición",
        "Procedimiento de colada y moldeo de lingotes",
    ],
    "recursos_humanos": [
        "Procedimiento para solicitud de permisos por enfermedad",
        "Política de capacitación y desarrollo de personal",
        "Requisitos para beneficios laborales en empresa minera",
        "Procedimiento de evaluación de desempeño",
        "Normativa de horas extras y sobretiempo",
    ],
    "seleccion_personal": [
        "Perfil requerido para puesto de operador de maquinaria pesada",
        "Procedimiento de verificación de antecedentes laborales",
        "Criterios de evaluación para candidatos técnicos",
        "Proceso de onboarding para nuevos empleados",
        "Requisitos médicos para trabajo en mina",
    ],
    "materias_primas": [
        "Especificaciones técnicas para bolas de molienda",
        "Criterios de evaluación de proveedores de reactivos",
        "Procedimiento de recepción de materiales",
        "Política de gestión de inventarios de seguridad",
        "Requisitos de calidad para aceite hidráulico",
    ],
    "finanzas": [
        "Procedimiento de aprobación de presupuesto operativo",
        "Indicadores financieros clave para operaciones mineras",
        "Política de control de costos por área",
        "Procedimiento de gestión de caja Chica",
        "Requisitos para elaboración de estados financieros",
    ],
    "legal": [
        "Requisitos para contrato de cesión de derechos mineros",
        "Procedimiento de obtención de licencia de operación",
        "Cláusulas obligatorias en contratos con proveedores",
        "Normativa de responsabilidad ambiental minera",
        "Procedimiento de resolución de conflictos laborales",
    ],
    "procesamiento": [
        "Parámetros óptimos del proceso de flotación",
        "Protocolo de control de calidad del concentrado",
        "Procedimiento de lixiviación con cianuro",
        "Optimización del rendimiento de concentración",
        "Control de consumo de reactivos flotation",
    ],
    "exportacion": [
        "Documentación requerida para exportación de lingotes de oro",
        "Incoterms aplicables a venta FOB Callao",
        "Procedimiento de desaduanaje en puerto de destino",
        "Certificados requeridos para exportación de metales",
        "Requisitos aduaneros para envíos a Suiza",
    ],
}


# Funciones de utilidad
def load_custom_prompts(department: str) -> List[str]:
    """Carga prompts personalizados desde archivo JSON"""
    prompt_file = PROMPTS_DIR / f"{department}.json"
    if prompt_file.exists():
        with open(prompt_file, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("prompts", [])
    return DEFAULT_PROMPTS.get(department, [])


def save_custom_prompts(department: str, prompts: List[str]):
    """Guarda prompts personalizados en archivo JSON"""
    PROMPTS_DIR.mkdir(parents=True, exist_ok=True)
    prompt_file = PROMPTS_DIR / f"{department}.json"
    with open(prompt_file, "w", encoding="utf-8") as f:
        json.dump(
            {"prompts": prompts, "updated_at": datetime.now().isoformat()},
            f,
            ensure_ascii=False,
            indent=2,
        )


def get_department_info(dept_key: str) -> Dict:
    """Obtiene información de un departamento"""
    return DEPARTMENTS.get(dept_key, {})


def simulate_agent_response(department: str, query: str) -> str:
    """Simula una respuesta del agente (en producción, esto llamaría al agente real)"""
    dept_info = get_department_info(department)
    responses = {
        "extraccion_minera": f"""
## Respuesta del Agente de Extracción Minera

**Consulta:** {query}

### Procedimiento Operativo Solicitado:

**1. Identificación del Proceso:**
- Tipo de operación: Extracción minera subterránea
- Normativa aplicable: DGM 2016, DS 023-2017-EM

**2. Pasos del Procedimiento:**

1. **Preparación:**
   - Verificar permisos de trabajo
   - Confirmar acceso a zona segura
   - Revisar equipo de protección personal (EPP)

2. **Ejecución:**
   - Seguimiento de protocolo de seguridad
   - Monitoreo continuo de condiciones
   - Documentación de actividades

3. **Cierre:**
   - Reporte de actividades
   - Verificación de área
   - Entrega de turno

**3. Normativas Vigentes:**
- ISO 45001:2018 - Sistema de gestión de seguridad y salud ocupacional
- Reglamento de seguridad mining - D.S. 023-2017-EM

**4. Contactos de Emergencia:**
- Supervisor de turno: [Extensión]
- Seguridad minera: [Extensión]
- Emergencia general: [Extensión]

*Nota: Esta es una respuesta generada para demostración.*
""",
        "fundicion": f"""
## Respuesta del Agente de Fundición

**Consulta:** {query}

### Información Técnica:

**1. Especificaciones del Proceso:**
- Temperatura de fusión: 1064°C (oro), 961°C (plata)
- Тип de crisol: Grafito con revestimiento refractario

**2. Parámetros de Control:**
- Temperatura de colada: 1100-1150°C
- Tiempo de fusión: 2-4 horas
- Atmosfera: Oxidante/Reductora según proceso

**3. Control de Calidad:**
- Análisis de composición química
- Inspección visual de lingotes
- Peso y dimensiones según estándar

**4. Normativa Aplicable:**
- ISO 9001:2015 - Sistema de gestión de calidad
- Estándares LMBA (London Bullion Market Association)
- Normativa ambiental MINAM para emisiones

*Nota: Esta es una respuesta generada para demostración.*
""",
    }

    default_response = f"""
## Respuesta del Agente - {dept_info.get("name", department)}

**Consulta:** {query}

### Información del Departamento:
- **Área:** {dept_info.get("description", "N/A")}
- **Skills disponibles:** {", ".join(dept_info.get("skills", []))}
- **Normativas aplicables:** {", ".join(dept_info.get("rules", []))}

### Respuesta:

Gracias por su consulta. El agente de {dept_info.get("name", department)} está procesando su solicitud.

**Skills activados:**
"""
    for skill in dept_info.get("skills", []):
        default_response += f"- {skill}\n"

    default_response += """
**Reglas aplicadas:**
"""
    for rule in dept_info.get("rules", []):
        default_response += f"- {rule}\n"

    default_response += """
*Nota: Esta es una respuesta de demostración. En producción, el agente LangChain procesará la consulta real.*
"""

    return responses.get(department, default_response)


# Inicializar estado de sesión
if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []
if "current_department" not in st.session_state:
    st.session_state.current_department = "extraccion_minera"
if "custom_prompts" not in st.session_state:
    st.session_state.custom_prompts = {}

# Sidebar
with st.sidebar:
    st.image(
        "https://img.icons8.com/external-flaticons-lineal-color-flat-icons/64/external-mining-industry-flaticons-lineal-color-flat-icons-2.png",
        width=50,
    )
    st.title("⛏️ Agentes Mineros")

    st.markdown("### 📋 Departamentos")

    # Selector de departamento
    dept_options = [
        f"{info['icon']} {info['name']}" for key, info in DEPARTMENTS.items()
    ]
    dept_keys = list(DEPARTMENTS.keys())

    selected_dept = st.radio(
        "Seleccionar Departamento",
        dept_options,
        index=dept_keys.index(st.session_state.current_department),
    )

    # Actualizar departamento actual
    new_dept = dept_keys[dept_options.index(selected_dept)]
    if new_dept != st.session_state.current_department:
        st.session_state.current_department = new_dept
        st.rerun()

    current_dept_info = DEPARTMENTS[st.session_state.current_department]

    st.markdown("---")
    st.markdown("### 🎯 Skills")
    for skill in current_dept_info.get("skills", []):
        st.markdown(f'<span class="skill-tag">{skill}</span>', unsafe_allow_html=True)

    st.markdown("### 📜 Rules")
    for rule in current_dept_info.get("rules", []):
        st.markdown(f'<span class="rule-tag">{rule}</span>', unsafe_allow_html=True)

    st.markdown("---")

    # Opciones de configuración
    with st.expander("⚙️ Configuración"):
        st.write("Configurar parámetros del agente")
        temperature = st.slider("Temperature", 0.0, 1.0, 0.1)
        max_tokens = st.slider("Max Tokens", 500, 4000, 2000)

# Contenido principal
st.markdown(
    '<p class="main-header">⛏️ Sistema de Agentes IA - Empresa Minera</p>',
    unsafe_allow_html=True,
)

# Tabs para diferentes vistas
tab1, tab2, tab3 = st.tabs(["💬 Chat", "📝 Prompts", "📊 Dashboard"])

with tab1:
    # Información del departamento seleccionado
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(f"### {current_dept_info['icon']} {current_dept_info['name']}")
        st.write(current_dept_info["description"])
    with col2:
        st.metric("Consultas", len(st.session_state.conversation_history))

    st.markdown("---")

    # Área de chat
    chat_container = st.container()

    # Mostrar historial de conversación
    with chat_container:
        for i, (role, message) in enumerate(st.session_state.conversation_history):
            if role == "user":
                st.markdown(
                    f"""
                <div style="text-align: right; margin: 10px 0;">
                    <span style="background: #E3F2FD; padding: 10px; border-radius: 10px; display: inline-block;">
                        👤 {message}
                    </span>
                </div>
                """,
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f"""
                <div style="text-align: left; margin: 10px 0;">
                    <span style="background: #E8F5E9; padding: 10px; border-radius: 10px; display: inline-block;">
                        🤖 {message}
                    </span>
                </div>
                """,
                    unsafe_allow_html=True,
                )

    # Input del usuario
    st.markdown("### 💭 Nueva Consulta")

    # Mostrar prompts de ejemplo
    st.markdown("**Prompts de ejemplo (clic para usar):**")
    example_prompts = DEFAULT_PROMPTS.get(st.session_state.current_department, [])

    for i, prompt in enumerate(example_prompts[:3]):
        if st.button(f"📌 {prompt[:60]}...", key=f"example_{i}"):
            st.session_state.current_query = prompt
            st.rerun()

    # Campo de texto
    query = st.text_area(
        "Escribe tu consulta:",
        value=st.session_state.get("current_query", ""),
        height=100,
        placeholder="Ej: ¿Cuál es el procedimiento para...?",
    )

    col1, col2 = st.columns([4, 1])
    with col1:
        send_button = st.button("🚀 Enviar Consulta")
    with col2:
        clear_button = st.button("🗑️ Limpiar")

    if clear_button:
        st.session_state.conversation_history = []
        if "current_query" in st.session_state:
            del st.session_state["current_query"]
        st.rerun()

    if send_button and query:
        # Agregar consulta al historial
        st.session_state.conversation_history.append(("user", query))

        # Simular respuesta del agente
        with st.spinner("🤔 Procesando consulta con el agente..."):
            response = simulate_agent_response(
                st.session_state.current_department, query
            )

        st.session_state.conversation_history.append(("assistant", response))
        if "current_query" in st.session_state:
            del st.session_state["current_query"]
        st.rerun()

with tab2:
    st.markdown("### 📝 Gestión de Prompts por Departamento")

    # Selector de departamento para editar prompts
    edit_dept = st.selectbox(
        "Seleccionar departamento para editar prompts:",
        options=dept_keys,
        format_func=lambda x: f"{DEPARTMENTS[x]['icon']} {DEPARTMENTS[x]['name']}",
        index=dept_keys.index(st.session_state.current_department),
    )

    # Cargar prompts actuales
    current_prompts = load_custom_prompts(edit_dept)

    st.markdown(f"#### Prompts para {DEPARTMENTS[edit_dept]['name']}")
    st.write("Edita los prompts que aparecerán como ejemplos en el chat:")

    # Editor de prompts
    edited_prompts = []
    for i, prompt in enumerate(current_prompts):
        col1, col2 = st.columns([5, 1])
        with col1:
            new_prompt = st.text_input(
                f"Prompt {i + 1}", value=prompt, key=f"prompt_{edit_dept}_{i}"
            )
            edited_prompts.append(new_prompt)
        with col2:
            if st.button("❌", key=f"del_prompt_{edit_dept}_{i}"):
                edited_prompts.remove(new_prompt)
                st.rerun()

    # Agregar nuevo prompt
    new_prompt = st.text_input("Agregar nuevo prompt:", key=f"new_prompt_{edit_dept}")
    if new_prompt and st.button("➕ Agregar", key=f"add_prompt_{edit_dept}"):
        edited_prompts.append(new_prompt)
        save_custom_prompts(edit_dept, edited_prompts)
        st.success("Prompt agregado!")
        st.rerun()

    # Guardar cambios
    if st.button("💾 Guardar Cambios", key=f"save_prompts_{edit_dept}"):
        save_custom_prompts(edit_dept, edited_prompts)
        st.success("Cambios guardados correctamente!")

    st.markdown("---")
    st.markdown("#### 📤 Importar/Exportar Prompts")

    col1, col2 = st.columns(2)
    with col1:
        uploaded_file = st.file_uploader("Importar prompts (JSON)", type=["json"])
        if uploaded_file:
            try:
                data = json.load(uploaded_file)
                if "prompts" in data:
                    save_custom_prompts(edit_dept, data["prompts"])
                    st.success("Prompts importados correctamente!")
                    st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")

    with col2:
        if st.button("📥 Exportar Prompts"):
            prompts_data = {
                "department": edit_dept,
                "prompts": edited_prompts,
                "exported_at": datetime.now().isoformat(),
            }
            st.download_button(
                label="📥 Descargar JSON",
                data=json.dumps(prompts_data, ensure_ascii=False, indent=2),
                file_name=f"prompts_{edit_dept}.json",
                mime="application/json",
            )

with tab3:
    st.markdown("### 📊 Dashboard de Agentes")

    # Métricas generales
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Departamentos", len(DEPARTMENTS))
    with col2:
        total_skills = sum(len(info["skills"]) for info in DEPARTMENTS.values())
        st.metric("Skills Totales", total_skills)
    with col3:
        total_rules = sum(len(info["rules"]) for info in DEPARTMENTS.values())
        st.metric("Rules Configuradas", total_rules)
    with col4:
        st.metric("Consultas Totales", len(st.session_state.conversation_history) // 2)

    st.markdown("---")

    # Distribución de consultas por departamento
    st.markdown("#### 📈 Distribución por Departamento")

    col1, col2 = st.columns(2)
    with col1:
        dept_data = {DEPARTMENTS[k]["name"]: k for k in DEPARTMENTS.keys()}
        selected_dash = st.selectbox("Ver detalles de:", options=list(dept_data.keys()))

    if selected_dash:
        dept_key = dept_data[selected_dash]
        dept_detail = DEPARTMENTS[dept_key]

        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"**Descripción:** {dept_detail['description']}")
        with col2:
            st.markdown(f"**Color:** {dept_detail['color']}")

        st.markdown("**Skills:**")
        for skill in dept_detail["skills"]:
            st.markdown(f"- {skill}")

        st.markdown("**Rules/Normativas:**")
        for rule in dept_detail["rules"]:
            st.markdown(f"- {rule}")

    st.markdown("---")

    # Configuración global
    st.markdown("#### ⚙️ Configuración del Sistema")

    config = load_config()

    col1, col2 = st.columns(2)
    with col1:
        st.write(f"**Proyecto:** {config.get('project', {}).get('name', 'N/A')}")
        st.write(f"**Versión:** {config.get('project', {}).get('version', 'N/A')}")
        st.write(f"**Proveedor LLM:** {config.get('llm', {}).get('provider', 'N/A')}")
    with col2:
        st.write(f"**Modelo:** {config.get('llm', {}).get('model', 'N/A')}")
        st.write(f"**Temperatura:** {config.get('llm', {}).get('temperature', 'N/A')}")
        st.write(f"**Max Tokens:** {config.get('llm', {}).get('max_tokens', 'N/A')}")

# Footer
st.markdown("---")
st.markdown(
    """
<div style="text-align: center; color: #666;">
    <p>🏭 Sistema de Agentes IA para Empresa Minera | v1.0.0</p>
    <p>Powered by LangChain + Streamlit</p>
</div>
""",
    unsafe_allow_html=True,
)
