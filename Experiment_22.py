"""Small probabilistic weather classifier from temperature and humidity."""
DATA = [("sunny", 30, 35), ("sunny", 28, 40), ("rainy", 22, 85), ("rainy", 24, 78), ("cloudy", 26, 60), ("cloudy", 25, 65)]
def predict(temp, humidity):
    # Gaussian naive Bayes with a small variance floor.
    labels = sorted({row[0] for row in DATA}); scores = {}
    for label in labels:
        rows = [(t,h) for y,t,h in DATA if y == label]
        score = len(rows) / len(DATA)
        for index, value in enumerate((temp, humidity)):
            vals = [r[index] for r in rows]; mean = sum(vals)/len(vals)
            var = max(sum((x-mean)**2 for x in vals)/len(vals), 1.0)
            score *= (2*3.14159*var)**-.5 * 2.71828**(-((value-mean)**2)/(2*var))
        scores[label] = score
    total = sum(scores.values())
    return {k:v/total for k,v in scores.items()}

if __name__ == "__main__":
    t, h = float(input("Temperature (C): ")), float(input("Humidity (%): "))
    probs = predict(t,h)
    for label, p in sorted(probs.items(), key=lambda x:-x[1]): print(f"{label}: {p:.1%}")
