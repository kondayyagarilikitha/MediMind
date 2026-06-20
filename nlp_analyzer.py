import re

medical_terms = {
    "hypertension": (
        "High Blood Pressure",
        "అధిక రక్తపోటు"
    ),

    "diabetes": (
        "High Blood Sugar",
        "అధిక రక్త చక్కెర"
    ),

    "anemia": (
        "Low Hemoglobin",
        "హీమోగ్లోబిన్ తక్కువ"
    ),

    "cholesterol": (
        "High Fat Levels in Blood",
        "రక్తంలో కొవ్వు స్థాయి ఎక్కువ"
    )
}


def simplify_terms(text):

    results = []

    lower_text = text.lower()

    for term, meanings in medical_terms.items():

        if term in lower_text:

            english = meanings[0]
            telugu = meanings[1]

            results.append(
                f"{term.title()} → {english} ({telugu})"
            )

    return results


def calculate_health_score(text):

    score = 100

    sugar = re.search(
        r"Blood Sugar.*?(\d+)",
        text,
        re.IGNORECASE
    )

    if sugar:

        sugar_value = int(sugar.group(1))

        if sugar_value > 180:
            score -= 20

        elif sugar_value > 140:
            score -= 10

    bp = re.search(
        r"Blood Pressure.*?(\d+)",
        text,
        re.IGNORECASE
    )

    if bp:

        bp_value = int(bp.group(1))

        if bp_value > 150:
            score -= 20

        elif bp_value > 130:
            score -= 10

    return max(score, 0)


def get_risk_level(score):

    if score >= 80:
        return "Low"

    elif score >= 60:
        return "Medium"

    return "High"


def generate_summary(text):

    english_summary = []
    telugu_summary = []

    lower_text = text.lower()

    if "hypertension" in lower_text:

        english_summary.append(
            "Blood pressure is higher than normal."
        )

        telugu_summary.append(
            "రక్తపోటు సాధారణ స్థాయి కంటే ఎక్కువగా ఉంది."
        )

    if "diabetes" in lower_text:

        english_summary.append(
            "Blood sugar level requires monitoring."
        )

        telugu_summary.append(
            "రక్తంలో చక్కెర స్థాయిని గమనించాలి."
        )

    if "cholesterol" in lower_text:

        english_summary.append(
            "Cholesterol level may be elevated."
        )

        telugu_summary.append(
            "కొలెస్ట్రాల్ స్థాయి ఎక్కువగా ఉండవచ్చు."
        )

    if len(english_summary) == 0:

        english_summary.append(
            "No major issues detected."
        )

        telugu_summary.append(
            "పెద్ద ఆరోగ్య సమస్యలు గుర్తించబడలేదు."
        )

    return english_summary, telugu_summary