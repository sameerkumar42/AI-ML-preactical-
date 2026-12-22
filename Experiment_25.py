"""Categorical Naive Bayes probabilities for a small outlook dataset."""
DATA = [("sunny","hot","no"),("sunny","mild","no"),("overcast","hot","yes"),
        ("rainy","mild","yes"),("rainy","cool","yes"),("sunny","cool","yes")]
def classify(outlook, temperature):
    classes = {"yes", "no"}; result = {}
    for label in classes:
        rows = [r for r in DATA if r[2] == label]
        # Laplace smoothing over 3 outlook and 3 temperature categories.
        p = len(rows)/len(DATA)
        for index, value in ((0,outlook),(1,temperature)):
            p *= (sum(r[index] == value for r in rows) + 1) / (len(rows) + 3)
        result[label] = p
    total = sum(result.values())
    return {k:v/total for k,v in result.items()}
if __name__ == "__main__":
    probs = classify("sunny", "cool")
    for k,v in probs.items(): print(f"Play={k}: {v:.2%}")
