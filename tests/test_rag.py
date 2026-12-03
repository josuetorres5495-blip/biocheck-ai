from unittest.mock import patch
from src.assistant import responder_consulta

@patch("src.assistant.recuperar_contexto")
def test_sin_contexto_devuelve_no_disponible(mock_rag):
    mock_rag.return_value = []
    res = responder_consulta("¿Cuál es el código de calibración del sensor de flujo?")
    assert res.estado == "NO_DISPONIBLE_EN_MANUAL"
    assert res.citas == []
