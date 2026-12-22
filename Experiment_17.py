"""Rule-based eligibility checker (example jurisdiction and policy)."""
def eligibility(age, employed=False):
    return {"voting": age >= 18, "driving": age >= 16,
            "employment": age >= 14 or (employed and age >= 14)}

if __name__ == "__main__":
    age = int(input("Enter age: "))
    for activity, allowed in eligibility(age).items():
        print(f"{activity.title()}: {'Eligible' if allowed else 'Not eligible'}")
