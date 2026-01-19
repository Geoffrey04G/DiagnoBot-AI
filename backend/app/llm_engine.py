def generate_advice(condition_map):
    if not condition_map:
        return (
            "Your symptoms do not clearly match common non-emergency conditions. "
            "Please monitor your health and consult a doctor if symptoms continue."
        )

    return (
        "Based on the symptoms you described, the listed conditions are commonly "
        "associated possibilities. This is not a diagnosis. If symptoms worsen, "
        "seek medical attention."
    )
