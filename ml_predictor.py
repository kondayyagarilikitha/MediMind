import pickle

model = pickle.load(
    open(
        "disease_model.pkl",
        "rb"
    )
)


def predict_health_risk(
        sugar,
        bp,
        hemoglobin
):

    prediction = model.predict(
        [[
            sugar,
            bp,
            hemoglobin
        ]]
    )[0]

    if prediction == 0:
        return "Low"

    elif prediction == 1:
        return "Medium"

    else:
        return "High"