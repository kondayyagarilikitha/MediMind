import re


def predict_diseases(report_text):

    predictions = []

    recommendations = []

    # Diabetes Detection

    sugar_match = re.search(
        r'Blood Sugar.*?(\d+)',
        report_text,
        re.IGNORECASE
    )

    if sugar_match:

        sugar = int(sugar_match.group(1))

        if sugar > 180:

            predictions.append(
                "🔴 Diabetes Risk : High"
            )

            recommendations.append(
                "Reduce sugar intake."
            )

            recommendations.append(
                "Exercise daily."
            )

        elif sugar > 125:

            predictions.append(
                "🟡 Diabetes Risk : Moderate"
            )

    # Hemoglobin Detection

    hb_match = re.search(
        r'Hemoglobin.*?(\d+\.?\d*)',
        report_text,
        re.IGNORECASE
    )

    if hb_match:

        hb = float(hb_match.group(1))

        if hb < 12:

            predictions.append(
                "🟠 Anemia Risk : Moderate"
            )

            recommendations.append(
                "Increase iron-rich foods."
            )

    # Blood Pressure Detection

    bp_match = re.search(
        r'Blood Pressure.*?(\d+)/(\d+)',
        report_text,
        re.IGNORECASE
    )

    if bp_match:

        systolic = int(bp_match.group(1))

        diastolic = int(bp_match.group(2))

        if systolic >= 140 or diastolic >= 90:

            predictions.append(
                "🔴 Hypertension Risk : High"
            )

            recommendations.append(
                "Monitor blood pressure regularly."
            )

    if len(predictions) == 0:

        predictions.append(
            "✅ No major disease risk detected."
        )

    if len(recommendations) == 0:

        recommendations.append(
            "Maintain a healthy lifestyle."
        )

    return predictions, recommendations