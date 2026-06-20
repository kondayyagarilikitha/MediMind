import pandas as pd

data = {
    "sugar": [90, 100, 120, 150, 180, 220, 250],
    "bp": [110, 120, 125, 135, 145, 155, 170],
    "hemoglobin": [14, 13, 12, 11, 10, 9, 8],
    "risk": [0, 0, 0, 1, 1, 2, 2]
}

df = pd.DataFrame(data)

print(df)