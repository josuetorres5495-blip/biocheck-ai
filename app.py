import streamlit as st
from src.assistant import responder_consulta, generar_checklist

st.set_page_config(page_title="BioCheck AI — Mindray WATO EX-65 Pro", page_icon="🩺", layout="wide")

st.title("🩺 BioCheck AI — Soporte Técnico Biomédico")
st.caption("Asistente RAG y Consola de Verificación Preoperatoria | Equipo: Mindray WATO EX-65 Pro")
st.warning("⚠️ Uso exclusivamente técnico y biomédico basado en el manual del fabricante. No utilizar para decisiones clínicas ni datos de pacientes.")

tab1, tab2 = st.tabs(["💬 Consulta Técnica al Manual", "✅ Generador de Checklist Preoperatorio"])

with tab1:
    consulta = st.text_area("Escribe tu consulta técnica sobre el equipo:", placeholder="Ej. ¿Cómo realizar la prueba de fugas del circuito respiratorio?")
    if st.button("Consultar Manual", type="primary"):
        with st.spinner("Consultando manual técnico..."):
            res = responder_consulta(consulta)
            if res.estado == "BLOQUEADO_SEGURIDAD":
                st.error(res.respuesta)
            elif res.estado == "NO_DISPONIBLE_EN_MANUAL":
                st.info(res.respuesta)
            else:
                st.success("Respuesta verificada en el manual:")
                st.write(res.respuesta)
                if res.citas:
                    st.subheader("📚 Citas del Manual")
                    for c in res.citas:
                        st.markdown(f"- **Página {c.pagina}:** _{c.fragmento}_")

with tab2:
    escenario = st.text_input("Escenario operativo:", value="Verificación preoperatoria estándar antes del primer caso del día")
    if st.button("Generar Checklist Estructurado"):
        with st.spinner("Generando checklist desde el manual..."):
            try:
                chk = generar_checklist(escenario)
                st.json(chk.model_dump())
            except Exception as e:
                st.error(str(e))
