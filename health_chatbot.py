import re


def get_health_response(question, report_text=""):

    question = question.lower()

    if "my health" in question:

        response = []

        sugar_match = re.search(
            r'Blood Sugar.*?(\d+)',
            report_text,
            re.IGNORECASE
        )

        bp_match = re.search(
            r'Blood Pressure.*?(\d+)/(\d+)',
            report_text,
            re.IGNORECASE
        )

        hb_match = re.search(
            r'Hemoglobin.*?(\d+\.?\d*)',
            report_text,
            re.IGNORECASE
        )

        if sugar_match:

            sugar = int(sugar_match.group(1))

            if sugar > 180:
                response.append(
                    "🔴 Your blood sugar is high."
                )

        if bp_match:

            systolic = int(bp_match.group(1))

            if systolic >= 140:
                response.append(
                    "🔴 Your blood pressure is high."
                )

        if hb_match:

            hb = float(hb_match.group(1))

            if hb < 12:
                response.append(
                    "🟠 Your hemoglobin is low."
                )

        if len(response) == 0:

            response.append(
                "✅ Your report looks normal."
            )

        return "\n".join(response)

    elif "diabetes" in question:

        return """
Diabetes is a condition where blood sugar becomes too high.

Tips:
• Reduce sugar intake
• Exercise daily
• Drink more water
"""

    elif "blood pressure" in question:

        return """
To control blood pressure:

• Reduce salt intake
• Exercise regularly
• Avoid stress
"""

    elif "hemoglobin" in question:

        return """
To improve hemoglobin:

• Eat spinach
• Eat dates
• Eat iron-rich foods
"""

    elif "cholesterol" in question:

        return """
To reduce cholesterol:

• Avoid oily foods
• Exercise regularly
• Eat fruits and oats
"""

    return """
I can help with:

• My Health
• Diabetes
• Blood Pressure
• Hemoglobin
• Cholesterol
"""