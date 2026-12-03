# 🩺 BioCheck AI — Soporte Técnico Biomédico (Mindray WATO EX-65 Pro)

Asistente técnico biomédico basado en arquitectura RAG (Retrieval-Augmented Generation) y consola de verificación preoperatoria para el equipo de anestesia **Mindray WATO EX-65 Pro**.

## Características Principales
- **Consultas Técnicas Verificadas:** Recuperación semántica sobre el manual oficial del fabricante (`ChromaDB` + `gemini-embedding-001`) con citas exactas por página.
- **Guardrails de Seguridad:** Bloqueo automático de intentos de *prompt injection* y consultas de carácter clínico/diagnóstico.
- **Generador de Checklist Preoperatorio:** Salidas estructuradas validadas con `Pydantic v2` y `gemini-3.5-flash-lite`.
- **Suite de Pruebas y Evaluación:** Pruebas unitarias (`pytest`) y evaluación automatizada sobre un *golden dataset* de 10 casos (`evals/`).

## Ejecución Rápida
```powershell
py -m pip install -r requirements.txt
py -m src.ingest
py -m streamlit run app.py
