"""Car fault diagnosis using IF-THEN production rules."""
RULES = [({"clicking", "no_start"}, "Weak or dead battery"),
         ({"no_crank", "lights_dim"}, "Check battery and connections"),
         ({"engine_cranks", "no_start"}, "Check fuel supply or ignition"),
         ({"overheating"}, "Check coolant level and radiator"),
         ({"squealing"}, "Check a loose or worn belt")]

def diagnose(symptoms):
    return [advice for conditions, advice in RULES if conditions <= set(symptoms)]

if __name__ == "__main__":
    symptoms = input("Symptoms (comma-separated; e.g. clicking,no_start): ").lower().replace(" ", "").split(",")
    results = diagnose(symptoms)
    print("Possible diagnosis:")
    print("\n".join("- " + r for r in results) if results else "No rule matched; consult a mechanic.")
