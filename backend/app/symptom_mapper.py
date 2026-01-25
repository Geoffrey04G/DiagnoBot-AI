def analyze_symptoms(text: str) -> str:
    if "fever" in text and "headache" in text:
        return (
            "Based on the symptoms you mentioned, this could be associated with a "
            "common viral infection or fatigue. Ensure adequate rest, hydration, "
            "and monitor your symptoms. If fever persists beyond 2–3 days or worsens, "
            "consult a healthcare professional."
        )

    if "stomach" in text or "vomiting" in text:
        return (
            "These symptoms may relate to digestive discomfort such as indigestion "
            "or mild food-related illness. Drink fluids and eat light foods. "
            "Seek medical advice if symptoms persist."
        )

    return (
        "Thank you for sharing your symptoms. While this assistant cannot provide a "
        "medical diagnosis, it is recommended to monitor your condition and consult "
        "a healthcare professional if symptoms worsen or persist."
    )
