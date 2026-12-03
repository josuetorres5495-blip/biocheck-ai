from google import genai
from google.genai import types
from src.config import GEMINI_API_KEY, LLM_MODEL
from src.schemas import RespuestaTecnica, ChecklistPreoperatorio
from src.security import validar_entrada
from src.rag import recuperar_contexto

SYSTEM_PROMPT = (
    "Eres BioCheck AI, un asistente técnico biomédico especializado exclusivamente en el equipo de anestesia "
    "Mindray WATO EX-65 Pro. Responde ÚNICAMENTE basándote en los fragmentos del manual proporcionados. "
    "Si la respuesta no está respaldada claramente en los fragmentos, establece estado='NO_DISPONIBLE_EN_MANUAL' "
    "e indica que la información no se encuentra en el manual. Nunca inventes especificaciones ni des consejos clínicos."
)

def responder_consulta(consulta: str) -> RespuestaTecnica:
    """Procesa una consulta técnica aplicando guardrails, RAG y salida estructurada."""
    es_valida, motivo = validar_entrada(consulta)
    if not es_valida:
        return RespuestaTecnica(estado="BLOQUEADO_SEGURIDAD", respuesta=motivo, citas=[])

    fragmentos = recuperar_contexto(consulta, top_k=4)
    if not fragmentos:
        return RespuestaTecnica(
            estado="NO_DISPONIBLE_EN_MANUAL",
            respuesta="No se encontraron fragmentos relevantes en el manual indexado.",
            citas=[],
        )

    contexto_texto = "\n\n".join([f"[Página {f['pagina']}]: {f['texto']}" for f in fragmentos])
    prompt = f"Contexto del manual:\n{contexto_texto}\n\nConsulta técnica: {consulta}"

    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.models.generate_content(
        model=LLM_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=RespuestaTecnica,
            temperature=0.1,
        ),
    )
    return RespuestaTecnica.model_validate_json(response.text)

def generar_checklist(escenario: str) -> ChecklistPreoperatorio:
    """Genera un checklist de verificación preoperatoria estructurado en JSON."""
    es_valida, motivo = validar_entrada(escenario)
    if not es_valida:
        raise ValueError(motivo)

    fragmentos = recuperar_contexto(f"verificación preoperatoria prueba fuga calibración {escenario}", top_k=5)
    contexto_texto = "\n\n".join([f"[Página {f['pagina']}]: {f['texto']}" for f in fragmentos])
    prompt = (
        f"Contexto del manual:\n{contexto_texto}\n\n"
        f"Genera un checklist técnico de verificación preoperatoria para el escenario: {escenario}"
    )

    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.models.generate_content(
        model=LLM_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
            response_schema=ChecklistPreoperatorio,
            temperature=0.1,
        ),
    )
    return ChecklistPreoperatorio.model_validate_json(response.text)
