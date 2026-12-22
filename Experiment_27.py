"""Predict exam performance from attendance and internal score."""
def predict(attendance, internal):
    if attendance < 60 or internal < 35: return "At risk"
    if attendance >= 85 and internal >= 75: return "Excellent"
    if attendance >= 75 and internal >= 60: return "Good"
    return "Pass"
if __name__ == "__main__":
    attendance = float(input("Attendance percentage: "))
    internal = float(input("Internal score (0-100): "))
    print("Predicted performance:", predict(attendance, internal))
