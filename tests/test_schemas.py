import pytest
from pydantic import ValidationError
from src.schemas import RespuestaTecnica, CitaManual, ChecklistPreoperatorio, ItemChecklist

def test_respuesta_tecnica_valida():
    cita = CitaManual(pagina=42, fragmento="La presión de suministro de O2 debe estar entre 280 y 600 kPa.")
    resp = RespuestaTecnica(estado="DISPONIBLE", respuesta="El rango es 280-600 kPa.", citas=[cita])
    assert resp.estado == "DISPONIBLE"
    assert resp.citas[0].pagina == 42

def test_respuesta_estado_invalido():
    with pytest.raises(ValidationError):
        RespuestaTecnica(estado="INVENTADO", respuesta="Texto")

def test_checklist_preoperatorio_valido():
    item = ItemChecklist(
        paso=1,
        componente="Suministro de gases",
        verificacion="Revisar manómetros de O2 y aire",
        criterio_aceptacion="Presión entre 280 y 600 kPa",
        pagina_referencia=35
    )
    chk = ChecklistPreoperatorio(escenario="Inicio de turno", items=[item])
    assert chk.equipo == "Mindray WATO EX-65 Pro"
    assert len(chk.items) == 1
