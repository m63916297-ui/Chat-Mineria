# Sistema de Agentes IA para Empresa Minera

Sistema de agentes LangChain para gestionar procedimientos operativos, normativa vigente y especificaciones técnicas en una empresa minera.

## 🚀 Características

- **9 Agentes especializados** por departamento
- **Skills y Rules** configurables por área
- **Workflow de orquestación** con LangGraph
- **Frontend Streamlit** para interacción
- **Gestión de prompts** cargables por departamento

## 📁 Estructura del Proyecto

```
mineria/
├── agents/
│   ├── base/           # Clase base del agente
│   └── departments/    # Agentes por departamento
├── config/             # Configuración YAML
├── data/
│   └── prompts/        # Prompts cargables por dept
├── rules/              # Registry de normativas
├── skills/             # Registry de habilidades
├── tools/              # Tools base del sistema
├── workflows/          # Orquestación de agentes
├── app.py              # Aplicación Streamlit
└── requirements.txt    # Dependencias
```

## 🏢 Departamentos

| Departamento | Descripción |
|-------------|-------------|
| Extracción Minera | Operaciones de extracción, perforación y voladura |
| Fundición | Procesos de fundición de metales y lingotes |
| Recursos Humanos | Administración de personal y relaciones laborales |
| Selección de Personal | Reclutamiento y evaluación de candidatos |
| Materias Primas | Abastecimiento y gestión de inventarios |
| Finanzas | Contabilidad, presupuestos y análisis financiero |
| Legal | Asuntos legales y cumplimiento normativo |
| Procesamiento | Concentración, flotación y lixiviación |
| Exportación | Logística y trámites de exportación |

## 🛠️ Instalación

```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar aplicación Streamlit
streamlit run app.py
```

## 🌐 Deployment en Streamlit Cloud

1. Subir el proyecto a GitHub
2. Crear cuenta en [Streamlit Cloud](https://streamlit.io/cloud)
3. Conectar repositorio
4. Configurar secrets (API keys)
5. Deploy

### Secrets requeridos (secrets.toml):

```toml
OPENAI_API_KEY = "sk-..."
```

## 💬 Uso

1. Seleccionar departamento del sidebar
2. Elegir prompt de ejemplo o escribir consulta
3. Enviar consulta
4. El agente responderá con información relevante

### Gestión de Prompts

- Ir a pestaña "Prompts"
- Seleccionar departamento
- Editar, agregar o eliminar prompts
- Importar/Exportar en JSON

## 🔧 Configuración

Editar `config/config.yaml` para modificar:

- Proveedor LLM y modelo
- Configuración de memoria
- Parámetros de workflows
- Configuración de logging

## 📋 Normativas Incluidas

- DGM 2016
- DS 023-2017-EM
- ISO 45001
- ISO 9001
- ISO 14001
- LGMPT
- NIC/NIIF
- Incoterms 2020

## 📝 Licencia

MIT License
