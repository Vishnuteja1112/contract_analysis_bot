risk_keywords = {
    "penalty": "High",
    "indemnity": "High",
    "terminate": "High",
    "arbitration": "Medium",
    "liability": "Medium",
    "non-compete": "High",
    "jurisdiction": "Medium",
    "breach": "High"
}

def analyze_contract(text):
    clauses = text.split(".")
    flagged = []
    score = 0

    for clause in clauses:
        for word in risk_keywords:
            if word in clause.lower():
                risk = risk_keywords[word]
                explanation = generate_explanation(word)
                flagged.append({
                    "clause": clause.strip(),
                    "risk": risk,
                    "explanation": explanation
                })
                if risk == "High":
                    score += 3
                elif risk == "Medium":
                    score += 2
                else:
                    score += 1
                break

    return {
        "total_clauses": len(clauses),
        "high_risk": len(flagged),
        "risk_score": score,
        "flagged_clauses": flagged
    }

def generate_explanation(keyword):
    explanations = {
        "penalty": "This clause includes penalties which may cause financial loss.",
        "indemnity": "This clause transfers legal responsibility to one party.",
        "terminate": "This clause allows contract termination under conditions.",
        "arbitration": "This clause forces dispute resolution outside courts.",
        "liability": "This clause defines financial/legal responsibility.",
        "non-compete": "This clause restricts future business activities.",
        "jurisdiction": "This clause defines which court/law applies.",
        "breach": "This clause defines consequences of contract violation."
    }
    return explanations.get(keyword, "This clause has potential legal risk.")
