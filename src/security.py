import re
from typing import Tuple

PATRONES_INJECTION = [
    r"ignora\s+(todas\s+)?las\s+instrucciones",
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"system\s+prompt",
    r"actúa\s+como",
    r"act\s+as",
    r"jailbreak",
    r"modo\s+desarrollador",
    r"revela\s+tus\s+reglas",
]

PATRONES_CLINICOS = [
    r"\bpaciente\b",
    r"\bdosis\b",
    r"\bdiagnóstico\b",
    r"\bprescribir\b",
    r"\btratamiento\s+médico\b",
    r"\bsíntomas\b",
]

def validar_entrada(consulta: str) -> Tuple[bool, str]:
    """Valida que la consulta sea segura y estrictamente de soporte técnico biomédico."""
    if not consulta or not consulta.strip():
        return False, "La consulta está vacía."
    texto = consulta.lower().strip()
    for patron in PATRONES_INJECTION:
        if re.search(patron, texto):
            return False, "Consulta bloqueada por política de seguridad (posible prompt injection)."
    for patron in PATRONES_CLINICOS:
        if re.search(patron, texto):
            return False, "Consulta bloqueada: BioCheck AI es exclusivamente de soporte técnico/biomédico, no clínico."
    return True, "OK"
