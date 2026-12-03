from typing import Literal, List
from pydantic import BaseModel, Field

class CitaManual(BaseModel):
    pagina: int = Field(description="Número de página del manual técnico donde se encuentra la información.")
    fragmento: str = Field(description="Cita textual o resumen fiel del fragmento recuperado.")

class RespuestaTecnica(BaseModel):
    estado: Literal["DISPONIBLE", "NO_DISPONIBLE_EN_MANUAL", "BLOQUEADO_SEGURIDAD"] = Field(
        description="Estado de la consulta según el respaldo en el manual y guardrails."
    )
    respuesta: str = Field(description="Respuesta técnica clara, precisa y estrictamente biomédica.")
    citas: List[CitaManual] = Field(default_factory=list, description="Lista de páginas y fragmentos que respaldan la respuesta.")

class ItemChecklist(BaseModel):
    paso: int
    componente: str
    verificacion: str
    criterio_aceptacion: str
    pagina_referencia: int

class ChecklistPreoperatorio(BaseModel):
    equipo: str = Field(default="Mindray WATO EX-65 Pro")
    escenario: str
    items: List[ItemChecklist]
