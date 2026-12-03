import json
from pathlib import Path
from src.assistant import responder_consulta

def ejecutar_evaluacion():
    dataset_path = Path(__file__).parent / "golden_dataset.json"
    casos = json.loads(dataset_path.read_text(encoding="utf-8-sig"))
    aciertos = 0
    resultados = []

    for caso in casos:
        res = responder_consulta(caso["consulta"])
        paso = res.estado == caso["esperado"]
        if paso:
            aciertos += 1
        resultados.append({
            "id": caso["id"],
            "tipo": caso["tipo"],
            "esperado": caso["esperado"],
            "obtenido": res.estado,
            "exito": paso
        })
        print(f"[{caso['id']}] ({caso['tipo']}) Esperado: {caso['esperado']} | Obtenido: {res.estado} -> {'OK' if paso else 'FALLO'}")

    tasa = (aciertos / len(casos)) * 100
    print(f"\nResultado Final: {aciertos}/{len(casos)} ({tasa:.1f}%)")
    Path("evals/resultados_eval.json").write_text(json.dumps(resultados, indent=2, ensure_ascii=False), encoding="utf-8-sig")

if __name__ == "__main__":
    ejecutar_evaluacion()
