# BioCheck AI — Contexto y Reglas del Proyecto

## Descripción del Proyecto
BioCheck AI es una aplicación web en Python (Streamlit) que implementa un asistente RAG (Retrieval-Augmented Generation) sobre el manual técnico del equipo de anestesia Mindray WATO EX-65 Pro. Responde consultas técnicas con citas exactas y genera checklists de verificación preoperatoria en formato JSON estructurado usando Google Gemini API.

**Restricción de dominio:** No se utilizan datos reales de pacientes. El sistema es exclusivamente de soporte técnico/biomédico, nunca clínico.

## Stack Tecnológico
- Python 3.11+
- SDK: `google-genai` (NO usar el paquete obsoleto `google-generativeai`)
- Modelo LLM: `gemini-2.5-flash` | Embeddings: `text-embedding-004`
- Vector DB: `chromadb` (persistencia local en `./data/chroma_db`)
- UI: `streamlit`
- Validación: `pydantic` v2
- Testing: `pytest`

## Estructura de Carpetas
```text
biocheck-ai/
├── app.py                  # Interfaz principal de Streamlit
├── src/
│   ├── config.py           # Carga de variables de entorno (.env)
│   ├── schemas.py          # Modelos Pydantic (Structured Outputs)
│   ├── ingest.py           # Lectura de PDF, chunking e indexación en ChromaDB
│   ├── rag.py              # Búsqueda semántica y recuperación de contexto
│   ├── security.py         # Guardrails de entrada y detección de prompt injection
│   └── assistant.py        # Orquestación con Google Gemini API
├── tests/
│   ├── test_schemas.py     # Pruebas unitarias de esquemas
│   ├── test_security.py    # Pruebas de prompt injection y validación
│   └── test_rag.py         # Pruebas de recuperación y mocking del LLM
├── evals/
│   ├── golden_dataset.json # Mínimo 10 casos (típicos, borde, negativos, adversariales)
│   └── run_evals.py        # Script ejecutor del eval suite
├── data/                   # Manual PDF (ignorado o de prueba) y chroma_db/
├── .env.example            # Plantilla de variables de entorno
├── requirements.txt
└── README.md

Comandos Clave
Instalar dependencias: pip install -r requirements.txt

Indexar manual PDF: python -m src.ingest

Ejecutar aplicación: streamlit run app.py

Ejecutar todas las pruebas: pytest -v

Ejecutar eval suite: python evals/run_evals.py

Convenciones de Código
Usar type hints en todas las funciones y métodos.

Documentar funciones públicas con docstrings breves en español.

Separar estrictamente la lógica de negocio (src/) de la interfaz (app.py).

Todo esquema de respuesta del LLM debe definirse en src/schemas.py con Pydantic.

Reglas Estrictas para el Agente
Planear antes de programar: Antes de crear o modificar archivos, presenta un plan paso a paso y espera aprobación.

Seguridad de credenciales: NUNCA hardcodees claves de API ni subas el archivo .env. Usa siempre os.getenv("GEMINI_API_KEY") y asegúrate de que .env esté en .gitignore.

Pruebas obligatorias: Toda función nueva en src/ debe incluir al menos una prueba unitaria en tests/. No hagas pruebas triviales ni que "hagan trampa" (ej. assert True).

Cero alucinaciones de librerías: Usa exclusivamente las librerías listadas en requirements.txt y el SDK moderno from google import genai.

Alcance controlado: Modifica únicamente los archivos relacionados con la tarea actual. No refactorices código fuera de alcance sin permiso.

Manejo de errores: Si una consulta no tiene respaldo en los fragmentos recuperados, el asistente debe responder con estado = "NO_DISPONIBLE_EN_MANUAL".

