import streamlit as st
import pdfplumber, docx, json, datetime
from risk_engine import analyze_contract
from fpdf import FPDF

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

def generate_pdf_report(result):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(0,10,"Contract Analysis Report",ln=True)
    pdf.cell(0,10,f"Total Clauses: {result['total_clauses']}",ln=True)
    pdf.cell(0,10,f"High Risk Clauses: {result['high_risk']}",ln=True)
    pdf.cell(0,10,f"Risk Score: {result['risk_score']}",ln=True)
    pdf.ln(5)

    for c in result["flagged_clauses"]:
        pdf.multi_cell(0,8,f"Clause: {c['clause']}")
        pdf.multi_cell(0,8,f"Explanation: {c['explanation']}")
        pdf.ln(2)

    pdf.output("contract_report.pdf")
    return "contract_report.pdf"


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

    # Generate PDF
    report_file = generate_pdf_report(result)

    with open(report_file, "rb") as f:
        st.download_button(
            label="📥 Download PDF Report",
            data=f,
            file_name="contract_report.pdf",
            mime="application/pdf"
        )

    log = {
        "filename": uploaded_file.name,
        "risk_score": result["risk_score"],
        "timestamp": str(datetime.datetime.now())
    }

    with open("audit_log.json", "a") as f:
        json.dump(log, f)
        f.write("\n")

    st.success("Audit log saved successfully!")

