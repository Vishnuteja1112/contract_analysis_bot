import streamlit as st
import pdfplumber, docx, json, datetime
from risk_engine import analyze_contract

st.set_page_config(page_title="Contract Risk Analysis Bot")

st.title("📄 Contract Analysis & Risk Assessment Bot")

uploaded_file = st.file_uploader("Upload Contract (PDF/DOCX/TXT)")

def extract_text(file):
    if file.name.endswith(".pdf"):
        with pdfplumber.open(file) as pdf:
            return " ".join(page.extract_text() for page in pdf.pages)
    elif file.name.endswith(".docx"):
        doc = docx.Document(file)
        return " ".join(p.text for p in doc.paragraphs)
    else:
        return file.read().decode("utf-8")

if uploaded_file:
    text = extract_text(uploaded_file)
    result = analyze_contract(text)

    st.subheader("📊 Contract Summary")
    st.write("Total Clauses:", result["total_clauses"])
    st.write("High Risk Clauses:", result["high_risk"])
    st.write("Overall Risk Score:", result["risk_score"])

    st.subheader("⚠️ Risky Clauses")
    for c in result["flagged_clauses"]:
        st.markdown(f"**Clause:** {c['clause']}")
        st.markdown(f"Risk: {c['risk']}")
        st.markdown(f"Explanation: {c['explanation']}")
        st.markdown("---")

    log = {
        "filename": uploaded_file.name,
        "risk_score": result["risk_score"],
        "timestamp": str(datetime.datetime.now())
    }

    with open("audit_log.json", "a") as f:
        json.dump(log, f)
        f.write("\n")

    st.success("Audit log saved successfully!")
